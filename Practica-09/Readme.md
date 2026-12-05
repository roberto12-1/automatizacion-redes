# Sistema Integrador de Automatización y Gestión de Dispositivos de Red

## Nombre del sistema
Sistema Integrador de Automatización y Gestión de Dispositivos de Red.

## Problema que busca resolver
En redes simuladas o en crecimiento, la gestión manual del inventario de equipos y la repetición de tareas de configuración o consulta suelen generar inconsistencias, pérdida de tiempo y errores humanos. Este proyecto centraliza la información de los dispositivos en un almacén estructurado, automatiza operaciones mediante scripts en Python y expone una API REST con manejo de errores para administrar y validar el estado de los dispositivos de forma controlada.

## Objetivo general
Integrar infraestructura de red simulada, scripts de automatización en Python, persistencia de datos en formato JSON y una API REST desarrollada en Flask para gestionar dispositivos de red, validar entradas y comprobar su funcionamiento mediante pruebas automatizadas y manuales en Postman.

## Arquitectura y componentes
El sistema se organiza en cinco componentes principales interconectados:
- **Infraestructura de red simulada (GNS3):** Topologías de red con routers, switches y segmentos IP configurados para pruebas de conectividad y automatización.
- **Scripts de automatización en Python:** Módulos encargados de automatizar tareas sobre dispositivos de red y ejecutar pruebas contra la API.
- **Almacenamiento de datos (`dispositivos.json`):** Archivo estructurado que almacena el inventario de dispositivos (`id`, `nombre`, `tipo`, `ip`, `estado`).
- **API REST (Flask):** Servicio web en `http://127.0.0.1:5000` que implementa operaciones CRUD sobre `/api/dispositivos` y responde con códigos HTTP y mensajes JSON claros ante errores.
- **Colección y evidencias de pruebas:** Colección de Postman, scripts de prueba, capturas de ejecución y tabla de resultados alojados en `docs/practica-09/`.

## Herramientas utilizadas
- **Python 3** y **Flask** (desarrollo de la API REST y scripts de automatización)
- **GNS3** (simulación de topologías y dispositivos de red)
- **Postman** (diseño de colección y pruebas funcionales / de error)
- **Visual Studio Code**, **Git** y **GitHub** (edición, control de versiones y documentación)

## Instrucciones de instalación y ejecución

1. Clonar el repositorio y entrar al directorio del proyecto:
   ```bash
   git clone <URL-DEL-REPOSITORIO>
   cd automatizacion-redes

   pip install flask requests


   python api_dispositivos.py


   python probar_api.py


   Scripts de automatización de red: Automatizan la interacción y configuración de dispositivos en las topologías simuladas.

API REST en Flask (api_dispositivos.py): Gestiona la lectura y escritura de dispositivos.json, valida campos obligatorios y formato JSON, y controla errores (400, 404, 405).

Script de pruebas (probar_api.py): Envía peticiones HTTP (GET, POST, PUT, DELETE y casos inválidos) hacia la API para verificar códigos de estado y respuestas JSON.


GET /api/dispositivos — Consulta el listado completo de dispositivos (200 OK).

GET /api/dispositivos/<int:id> — Consulta un dispositivo por identificador (200 OK o 404 Not Found).

POST /api/dispositivos — Registra un nuevo dispositivo con Content-Type: application/json (201 Created o 400 Bad Request).

PUT /api/dispositivos/<int:id> — Actualiza los datos de un dispositivo existente (200 OK, 400 Bad Request o 404 Not Found).

DELETE /api/dispositivos/<int:id> — Elimina un dispositivo por identificador (200 OK o 404 Not Found).

Cualquier método HTTP no habilitado en un endpoint devuelve 405 Method Not Allowed en formato JSON.



Las evidencias, capturas, colección de Postman y tabla de resultados se encuentran en docs/practica-09/, cubriendo:

Pruebas funcionales exitosas: consulta general, consulta individual, registro, actualización y eliminación.

Pruebas de manejo de errores: consulta o actualización de ID inexistente (404), registro con campos obligatorios faltantes (400), envío de JSON inválido (400) y uso de método HTTP no permitido (405).



El sistema logró integrar la simulación de red, la automatización con Python, la persistencia en dispositivos.json y una API REST en Flask capaz de responder de forma controlada ante peticiones válidas e inválidas. A través de esta práctica y de la asignatura Automatización de Infraestructura Digital I, el equipo reforzó el uso de automatización para reducir errores manuales, validar servicios web y mantener repositorios limpios y documentados sin exponer credenciales ni datos sensibles. Como mejoras futuras se plantean incorporar autenticación, una base de datos relacional y la ejecución directa de comandos sobre nodos de red desde la API.




