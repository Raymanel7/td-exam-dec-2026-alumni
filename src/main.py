import os
import sys
import json
import time
import socket
from datetime import datetime, timezone
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, Response, status
from pydantic import BaseModel
import redis.asyncio as redis
import uvicorn

CONFIG_FILE_PATH = os.environ.get('CONFIG_FILE_PATH', '/etc/config/config.json')
SECRET_FILE_PATH = os.environ.get('SECRET_FILE_PATH', '/etc/secrets/password')

START_TIME = time.time()
POD_NAME = socket.gethostname()

if not os.path.exists(CONFIG_FILE_PATH):
    print(f"[CONFIG ERROR] Configuration file not found at {CONFIG_FILE_PATH}", file=sys.stderr)
    sys.exit(1)

try:
    with open(CONFIG_FILE_PATH, 'r', encoding='utf-8') as f:
        file_config = json.load(f)
except Exception as e:
    print(f"[CONFIG ERROR] Failed to parse {CONFIG_FILE_PATH}: {e}", file=sys.stderr)
    sys.exit(1)

if not os.path.exists(SECRET_FILE_PATH):
    print(f"[SECRET ERROR] Secret file not found at {SECRET_FILE_PATH}", file=sys.stderr)
    sys.exit(1)

try:
    with open(SECRET_FILE_PATH, 'r', encoding='utf-8') as f:
        REDIS_PASSWORD = f.read().strip()
except Exception as e:
    print(f"[SECRET ERROR] Failed to read {SECRET_FILE_PATH}: {e}", file=sys.stderr)
    sys.exit(1)

PORT = int(file_config.get('port', 8080))
REDIS_WRITE_HOST = file_config.get('redis_write_host')
REDIS_READ_HOST = file_config.get('redis_read_host')
REDIS_PORT = int(file_config.get('redis_port', 6379))

print(f"[INIT] Starting api-gw on pod: {POD_NAME}")
print(f"[INIT] Write target (Headless/Master): {REDIS_WRITE_HOST}:{REDIS_PORT}")
print(f"[INIT] Read target (ClusterIP/Replicas): {REDIS_READ_HOST}:{REDIS_PORT}")

write_client = redis.Redis(
    host=REDIS_WRITE_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True,
    socket_timeout=3.0,
    socket_connect_timeout=3.0,
    retry_on_timeout=True
)

read_client = redis.Redis(
    host=REDIS_READ_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True,
    socket_timeout=3.0,
    socket_connect_timeout=3.0,
    retry_on_timeout=True
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await write_client.aclose()
    await read_client.aclose()

app = FastAPI(title="api-gw", lifespan=lifespan)

class NoteCreate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

@app.get('/live')
async def live():
    return {
        "status": "alive",
        "api_pod": POD_NAME,
        "uptime_seconds": int(time.time() - START_TIME),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get('/health')
async def health(response: Response):
    write_status = 'down'
    read_status = 'down'

    try:
        write_ping = await write_client.ping()
        if write_ping:
            write_status = 'up'
    except Exception as err:
        write_status = f"error: {str(err)}"

    try:
        read_ping = await read_client.ping()
        if read_ping:
            read_status = 'up'
    except Exception as err:
        read_status = f"error: {str(err)}"

    is_healthy = (write_status == 'up' and read_status == 'up')
    can_serve_traffic = (read_status == 'up')

    if not can_serve_traffic:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    status_str = 'healthy' if is_healthy else ('degraded (read-only)' if can_serve_traffic else 'down')

    return {
        "status": status_str,
        "api_pod": POD_NAME,
        "redis_write_master": {
            "host": REDIS_WRITE_HOST,
            "status": write_status
        },
        "redis_read_cluster": {
            "host": REDIS_READ_HOST,
            "status": read_status
        },
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get('/info')
async def info():
    return {
        "service": "api-gw",
        "api_pod": POD_NAME,
        "description": "Kubernetes Microservice with Redis Read/Write Separation",
        "config_source": CONFIG_FILE_PATH,
        "secret_source": SECRET_FILE_PATH,
        "configuration": {
            "port": PORT,
            "redis_write_host": REDIS_WRITE_HOST,
            "redis_read_host": REDIS_READ_HOST,
            "redis_port": REDIS_PORT
        },
        "routing_rules": {
            "writes": f"POST /notes -> Routed directly via Headless Service ({REDIS_WRITE_HOST}:{REDIS_PORT}) to Master (redis-0)",
            "reads": f"GET /notes -> Routed via ClusterIP Service ({REDIS_READ_HOST}:{REDIS_PORT}) load-balanced across Redis instances"
        },
        "system": {
            "python_version": sys.version.split()[0],
            "hostname": socket.gethostname(),
            "uptime_seconds": int(time.time() - START_TIME)
        }
    }

@app.post('/notes', status_code=status.HTTP_201_CREATED)
async def create_note(payload: NoteCreate, response: Response):
    if not payload.title or not payload.content:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {
            "error": "Missing fields",
            "message": 'Please provide both "title" and "content" in JSON body.'
        }

    try:
        note_id = await write_client.incr('notes:counter')
        note_key = f"note:{note_id}"

        note_data = {
            "id": str(note_id),
            "title": str(payload.title),
            "content": str(payload.content),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "created_by_pod": POD_NAME
        }

        await write_client.hset(note_key, mapping=note_data)
        await write_client.sadd('notes:all_ids', note_id)

        print(f"[WRITE] Created note #{note_id} via {REDIS_WRITE_HOST}")

        return {
            "success": True,
            "message": "Note created successfully on Redis Master",
            "data": note_data,
            "routing_info": {
                "operation": "WRITE",
                "invoked_service": "redis-hl-svc (Headless -> redis-0)",
                "target_host": REDIS_WRITE_HOST,
                "served_by_api_pod": POD_NAME
            }
        }
    except Exception as err:
        print(f"[WRITE ERROR] {err}", file=sys.stderr)
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {
            "success": False,
            "error": "Database write service temporarily unavailable",
            "message": "Redis master is currently unavailable for write operations.",
            "details": str(err),
            "target_host": REDIS_WRITE_HOST
        }

@app.get('/notes')
async def get_notes(response: Response):
    try:
        ids = await read_client.smembers('notes:all_ids')
        notes = []
        for note_id in ids:
            note = await read_client.hgetall(f"note:{note_id}")
            if note and 'id' in note:
                notes.append(note)

        notes.sort(key=lambda x: int(x['id']))

        return {
            "success": True,
            "count": len(notes),
            "notes": notes,
            "routing_info": {
                "operation": "READ",
                "invoked_service": "redis-svc (ClusterIP Service)",
                "target_host": REDIS_READ_HOST,
                "served_by_api_pod": POD_NAME
            }
        }
    except Exception as err:
        print(f"[READ ERROR] {err}", file=sys.stderr)
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {
            "success": False,
            "error": "Failed to read notes from Redis ClusterIP",
            "details": str(err),
            "target_host": REDIS_READ_HOST
        }

@app.get('/notes/{note_id}')
async def get_note(note_id: str, response: Response):
    try:
        note = await read_client.hgetall(f"note:{note_id}")
        if not note or 'id' not in note:
            response.status_code = status.HTTP_404_NOT_FOUND
            return {
                "success": False,
                "error": f"Note with id {note_id} not found."
            }

        return {
            "success": True,
            "note": note,
            "routing_info": {
                "operation": "READ",
                "invoked_service": "redis-svc (ClusterIP Service)",
                "target_host": REDIS_READ_HOST,
                "served_by_api_pod": POD_NAME
            }
        }
    except Exception as err:
        print(f"[READ ERROR] {err}", file=sys.stderr)
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {
            "success": False,
            "error": f"Failed to retrieve note {note_id}",
            "details": str(err)
        }

@app.delete('/notes/{note_id}')
async def delete_note(note_id: str, response: Response):
    try:
        deleted = await write_client.delete(f"note:{note_id}")
        await write_client.srem('notes:all_ids', note_id)

        if not deleted:
            response.status_code = status.HTTP_404_NOT_FOUND
            return {
                "success": False,
                "error": f"Note with id {note_id} not found."
            }

        return {
            "success": True,
            "message": f"Note {note_id} deleted successfully on Redis Master",
            "routing_info": {
                "operation": "WRITE (DELETE)",
                "invoked_service": "redis-hl-svc (Headless -> redis-0)",
                "target_host": REDIS_WRITE_HOST,
                "served_by_api_pod": POD_NAME
            }
        }
    except Exception as err:
        print(f"[DELETE ERROR] {err}", file=sys.stderr)
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {
            "success": False,
            "error": "Database write service temporarily unavailable",
            "message": "Redis master is currently unavailable for delete operations.",
            "details": str(err)
        }

if __name__ == '__main__':
    print(f"[READY] api-gw listening on port {PORT}")
    uvicorn.run(app, host='0.0.0.0', port=PORT, access_log=False)

#3