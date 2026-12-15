# Consideraciones del examen

* 0.2 puntos cada pregunta correcta (4 puntos en total sobre las 20 que se seleccionarán).
* No penalizan las respuestas incorrectas.
* Todas las preguntas pueden tener **una,dos o tres respuestas válidas**, siendo necesario marcar todas las opciones correctas para obtener la puntuación de la misma.

---

### 1. ¿Cuáles de las siguientes son características fundamentales del Cloud Computing?
A) Acceso bajo demanda  
B) Elasticidad rápida  
C) Uso medido de los recursos  
D) Hardware dedicado de forma permanente para cada cliente  

**Respuestas correctas:** 

--- A,B,C

### 2. ¿Qué modelos de servicio cloud requieren que el cliente gestione o desarrolle código de aplicación?
A) PaaS  
B) FaaS  
C) SaaS  
D) Cloud Storage  

**Respuestas correctas:**

---A,B

### 3. ¿Qué afirmaciones sobre IAM en Google Cloud son correctas?
A) Una política de IAM define quién puede hacer qué sobre qué recurso.  
B) Un rol es una colección de permisos.  
C) Una cuenta de servicio puede ser un principal.  
D) IAM está limitado únicamente a los recursos de red.  

**Respuestas correctas:** 

--- A,B,C

### 4. ¿Qué afirmaciones sobre las Service Accounts son correctas?
A) Están destinadas principalmente a aplicaciones y cargas de trabajo.  
B) Se identifican mediante una dirección de correo electrónico.  
C) Pueden recibir permisos sobre recursos.  
D) Solo pueden ser utilizadas por usuarios humanos.  

**Respuestas correctas:** 

---A,B,C

### 5. ¿Qué comandos interactúan directamente con máquinas virtuales de Compute Engine?
A) `gcloud compute instances list`  
B) `gcloud compute ssh VM_NAME`  
C) `gcloud projects list`  
D) `gcloud auth login`  

**Respuestas correctas:** 

---A,B

### 6. ¿Qué afirmaciones sobre las VPC de Google Cloud son correctas?
A) Una VPC es un recurso global.  
B) Las VPC proporcionan capacidades de firewall.  
C) Diferentes VPC están aisladas lógicamente entre sí.  
D) Una subred puede abarcar múltiples regiones.  

**Respuestas correctas:**

---A,B,C

### 7. ¿Qué funcionalidades de Google Cloud están destinadas a interconectar redes?
A) VPC Peering  
B) Shared VPC  
C) Cloud Storage  
D) Cloud SQL  

**Respuestas correctas:**

---A,B

### 8. ¿Qué afirmaciones sobre los contenedores son correctas?
A) Los contenedores proporcionan mas aislamiento que las máquinas virtuales.  
B) Los contenedores son más ligeros que las máquinas virtuales.  
C) Los contenedores requieren un container runtime.  
D) Las imágenes de contenedor se convierten en contenedores durante la ejecución.  

**Respuestas correctas:**

---B,C,D


### 9. ¿Qué tipos de sondas (probes) pueden utilizarse como liveness probes en Kubernetes?
A) HTTP GET  
B) TCP Socket  
C) ICMP Ping  
D) Exec  

**Respuestas correctas:**

---A,B,D


### 10. ¿Qué recurso de Kubernetes está específicamente diseñado para desplegar aplicaciones con estado que requieren identidades estables y almacenamiento persistente?
A) Deployment  
B) ReplicaSet  
C) StatefulSet  
D) ConfigMap  

**Respuesta correcta:**

---C

### 11. Selecciona la afirmación incorrecta sobre los comandos del ciclo de vida en Terraform:

* A) `terraform init` descarga los proveedores definidos en el código.
* B) `terraform validate` verifica la sintaxis de los archivos `.tf`.
* C) `terraform destroy` elimina los recursos gestionados en el estado.
* D) `terraform plan` aplica cambios en la nube sin pedir confirmación.

**Respuesta correcta:**

---D

### 12. Selecciona la afirmación incorrecta sobre Google Cloud Run:

* A) Exige usar exclusivamente imágenes basadas en Debian Linux.
* B) Escala automáticamente a cero cuando no recibe tráfico.
* C) Permite configurar límites de CPU y memoria por revisión.
* D) Puede ejecutar contenedores sin estado activados por peticiones HTTP.

**Respuesta correcta:**

---A


### 13. Respecto a los tipos de métricas en Prometheus, marca las afirmaciones correctas:

* A) `Counter` es un valor acumulativo que solo aumenta o se reinicia.
* B) `Gauge` representa valores que pueden subir y bajar libremente.
* C) `Histogram` almacena únicamente cadenas de texto de los logs.
* D) `Summary` elimina la necesidad de calcular percentiles.

**Respuestas correctas:**

---A,B

### 14. Sobre la sintaxis y ejecución de workflows en GitHub Actions, selecciona las opciones correctas:

* A) Los archivos de definición utilizan formato YAML.
* B) Cada `step` dentro de un mismo `job` usa un runner distinto.
* C) El contexto `secrets` permite acceder a credenciales cifradas.
* D) Los workflows solo se disparan mediante eventos `push`.

**Respuestas correctas:**

---A,C


### 15. Selecciona la afirmación incorrecta sobre Google Cloud Logging:

* A) Permite crear métricas basadas en logs para generar alertas.
* B) Incluye el Explorador de registros para consultas avanzadas.
* C) Exporta logs a Cloud Storage o BigQuery mediante sumideros.
* D) Exige instalar agentes externos en Cloud Run para capturar logs.

**Respuesta correcta:** 

---D

### 16. Selecciona la afirmación incorrecta sobre Terraform Providers y Modules:

* A) Los módulos permiten encapsular y reutilizar bloques de código.
* B) Un archivo puede usar varios proveedores simultáneamente.
* C) `terraform get` descarga los módulos referenciados en el código.
* D) Los proveedores se ejecutan dentro del navegador del usuario.

**Respuesta correcta:** 

---D

### 17. Selecciona la afirmación incorrecta sobre el flujo de trabajo y áreas en Git:

* A) `git stash` guarda temporalmente cambios sin confirmar.
* B) `git diff --staged` muestra cambios listos para el commit.
* C) `git reset --soft` mantiene los cambios en el área de preparación.
* D) `git revert` reescribe el historial eliminando commits anteriores.

**Respuesta correcta:** 

---D

### 18. Selecciona la afirmación incorrecta sobre la arquitectura serverless en GCP:

* A) Cloud Run permite configurar un mínimo de instancias activas.
* B) Cloud Run impide conectarse a bases de datos privadas en VPC.
* C) Cloud Functions 2.ª gen soporta tráfico dividido por revisiones.
* D) Eventarc enruta eventos desde servicios de GCP hacia Cloud Run.

**Respuesta correcta:**

---B

### 19. Sobre la integración continua en GitHub Actions, selecciona las opciónes correctas:

* A) `actions/checkout` descarga el código del repositorio en el runner.
* B) `actions/cache` acelera builds guardando dependencias previas.
* C) Los runners alojados en GitHub conservan archivos entre ejecuciones.
* D) Un workflow solo puede usar acciones creadas por GitHub.

**Respuestas correctas:**

--- A,B

### 20. Selecciona la afirmación incorrecta sobre ramas remotas y sincronización en Git:

* A) `git fetch` descarga cambios remotos sin integrarlos en tu rama.
* B) `git pull` equivale a ejecutar `git fetch` seguido de `git merge`.
* C) `git push -u` vincula la rama local con su rama remota.
* D) `git clone` descarga únicamente el último commit sin historial.

**Respuesta correcta:**

---D