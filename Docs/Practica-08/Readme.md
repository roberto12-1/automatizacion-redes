# Documentación Técnica — API de Automatización de Redes (Práctica 08)

## 1. Objetivo de la API
Desarrollar una API REST con Flask que permita consultar, registrar, actualizar y eliminar dispositivos de red de forma persistente utilizando el archivo `data/dispositivos.json`, validando los datos recibidos y devolviendo códigos de estado HTTP adecuados.

## 2. Tecnologías utilizadas
* **Python 3**
* **Flask** (microframework web para definir rutas HTTP, recibir JSON y devolver respuestas JSON)
* **Módulos estándar de Python:** `json`, `pathlib` y `unittest`
* **Herramientas de prueba:** Navegador web, script de prueba en Python y/o Postman

## 3. Estructura de archivos
```text
automatizacion-redes/
├── data/
│   └── dispositivos.json
├── docs/
│   └── practica-08/
│       └── README.md
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── tests/
└── requirements.txt

pip install -r requirements.txt


python src/api/app.py


 Descripción de cada endpoint
GET / — Verifica que el servidor Flask está en ejecución y devuelve un mensaje de estado (200).

GET /api/dispositivos — Devuelve la lista completa de dispositivos registrados en dispositivos.json (200).

GET /api/dispositivos/int:id — Busca un dispositivo por su identificador (id); si existe devuelve el registro (200) y si no existe devuelve error (404).

POST /api/dispositivos — Valida el objeto JSON recibido, asigna un nuevo id incremental y guarda el registro en dispositivos.json (201 si se crea, 400 si faltan campos o son inválidos).

PUT /api/dispositivos/int:id — Valida los campos obligatorios y reemplaza los datos de un dispositivo existente por su id (200 si se actualiza, 400 si hay datos inválidos, 404 si no existe).

DELETE /api/dispositivos/int:id — Elimina un dispositivo por su id y actualiza dispositivos.json (200 si se elimina, 404 si no existe).

Explicación de las operaciones CRUD
Create (POST): Recibe un JSON con nombre, tipo, ip y estado, verifica que sean cadenas no vacías, calcula el siguiente id disponible y guarda el nuevo registro en dispositivos.json.

Read (GET): Lee el archivo dispositivos.json para consultar todos los dispositivos o localizar uno específico mediante su identificador numérico.

Update (PUT): Comprueba los campos obligatorios, localiza el dispositivo por id, actualiza sus campos editables y persiste el cambio en el archivo JSON.

Delete (DELETE): Busca el registro por id, lo elimina de la lista y guarda la versión actualizada en dispositivos.json.
Inicio de la aplicación Flask con python src/api/app.py y comprobación en http://127.0.0.1:5000/.

Pruebas de GET, POST, PUT y DELETE, incluyendo validación de respuestas 400 y 404.

Persistencia de cambios en data/dispositivos.json antes y después de reiniciar el servidor.

Ejecución de pruebas unitarias existentes con python -m unittest discover -s tests -v.


La construcción de la API con Flask permitió administrar el inventario de dispositivos de red mediante operaciones CRUD respaldadas por persistencia en JSON. La validación de campos obligatorios y el manejo de códigos HTTP fortalecieron la confiabilidad del servicio, manteniendo la compatibilidad con las funciones y pruebas unitarias de la práctica anterior.
