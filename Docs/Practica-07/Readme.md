1. Objetivo de la actividad
Estructurar el inventario de dispositivos de red de nuestra topología simulada en GNS3 dentro del repositorio automatizacion-redes, almacenarlo en formato JSON, implementar y validar funciones en Python para su consulta y verificación, construir pruebas unitarias con unittest, comparar formatos de intercambio de datos (JSON, YAML y XML) y diseñar los fundamentos y endpoints de una API REST para administrar los equipos.

2. Descripción de los datos utilizados
Tomamos los equipos de nuestra topología en GNS3 (routers y switches de red/LAN) y registramos para cada uno su identificador único (id), nombre (nombre), tipo de dispositivo (tipo), dirección IP (ip), estado (estado) y un campo descriptivo adicional como función o ubicación dentro de la red.

3. Explicación de los formatos JSON, YAML y XML
Representamos el mismo dispositivo (Router-R1) en los tres formatos para analizar sus diferencias:

JSON: Estructura basada en llaves {} y corchetes [] con pares clave-valor y tipos de dato claros. Es ligero, muy usado en APIs y cuenta con el módulo nativo json en Python.

YAML: Formato basado en sangría (indentación) y muy legible para lectura humana, aunque sensible a espacios y dependiente de librerías externas como PyYAML en Python.

XML: Formato jerárquico basado en etiquetas de apertura y cierre (<dispositivo>...</dispositivo>). Es más extenso y verboso, aunque útil en entornos que requieren esquemas o atributos XML.

Para el proyecto elegimos JSON como formato principal por su compatibilidad nativa en Python, claridad estructural y facilidad de integración con servicios REST.

4. Descripción de las funciones desarrolladas
En src/gestion_datos.py implementamos tres funciones principales:

cargar_dispositivos(ruta): Recibe la ruta del archivo JSON, lo abre en UTF-8 mediante pathlib.Path y devuelve la estructura cargada con json.load().

buscar_dispositivo(dispositivos, identificador): Recorre la lista de dispositivos y devuelve el registro cuyo id coincide con el buscado, o None si no existe.

validar_dispositivo(dispositivo): Verifica que el registro sea un diccionario, contenga los campos obligatorios (nombre, tipo, ip, estado), que cada uno sea str y que no esté vacío tras aplicar strip().

Además, creamos un script de prueba (src/prueba_gestion.py) para verificar la carga de data/dispositivos.json y la consulta de un dispositivo por ID.

5. Explicación de las pruebas unitarias
En tests/test_gestion_datos.py creamos la clase TestGestionDatos heredando de unittest.TestCase con setUp() para preparar datos de prueba y tempfile.TemporaryDirectory() para probar la lectura JSON sin alterar data/dispositivos.json.

Cubrimos las pruebas base y agregamos casos adicionales para alcanzar al menos 8 pruebas unitarias:

Búsqueda de un dispositivo existente (assertEqual).

Búsqueda de un dispositivo inexistente (assertIsNone).

Validación de un dispositivo completo y correcto (assertTrue).

Validación de un dispositivo incompleto (assertFalse).

Carga de dispositivos desde un archivo JSON temporal (assertEqual).

Rechazo cuando el nombre está vacío o solo contiene espacios (assertFalse).

Rechazo cuando la dirección IP está vacía (assertFalse).

Rechazo cuando un campo obligatorio tiene un tipo de dato incorrecto (assertFalse).

6. Comandos utilizados para ejecutar las pruebas
Desde la carpeta raíz del repositorio en la terminal de Visual Studio Code ejecutamos:
python -m unittest discover -s tests -v
python src/prueba_gestion.py
python src/prueba_gestion.py
7. Resultados obtenidos
Al ejecutar python -m unittest discover -s tests -v, todas las pruebas unitarias se ejecutaron y pasaron correctamente (OK), confirmando el comportamiento esperado tanto en entradas válidas como en casos de error o ausencia de registros. Cuando surgieron ajustes o fallos durante el desarrollo, revisamos el mensaje de error en terminal y corregimos la lógica o los datos de prueba sin alterar aserciones válidas para forzar un resultado positivo.

8. Conceptos fundamentales de API REST
API: Conjunto de reglas y puntos de acceso que permiten que dos programas o módulos se comuniquen entre sí.

Función en un sistema: Separa responsabilidades, estandariza el intercambio de datos y facilita integrar interfaces o scripts de automatización con la lógica del sistema.

REST: Estilo arquitectónico para servicios web basado en HTTP donde los recursos se identifican mediante URLs y las peticiones son sin estado (stateless).

Recurso: Entidad o conjunto de datos administrado por el sistema (en este caso, los dispositivos de red).

Endpoint: Ruta o URL específica asociada a un método HTTP para operar sobre un recurso.

Protocolo HTTP: Protocolo de red que define cómo viajan las peticiones y respuestas entre cliente y servidor.

Solicitud vs. respuesta HTTP: La solicitud (request) es lo que pide el cliente (método, ruta, datos); la respuesta (response) es lo que devuelve el servidor (código de estado, cabeceras y cuerpo).

Métodos GET, POST, PUT y DELETE: Consultar (GET), crear (POST), actualizar (PUT) y eliminar (DELETE) recursos.

Códigos de estado HTTP: Códigos numéricos que indican el resultado de la operación (200 OK, 201 Created, 400 Bad Request, 404 Not Found, 500 Internal Server Error).

10. Conclusiones del equipo
En conclusión, organizar los datos de los dispositivos de red de manera estructurada es fundamental porque separa la información del código, evita duplicidades o inconsistencias y permite consultar, validar y automatizar los equipos de forma confiable en nuestra topología de GNS3. Para este intercambio de información, JSON ofrece grandes ventajas frente a otros formatos: es ligero, legible, conserva tipos de datos básicos, tiene soporte nativo en Python sin dependencias externas y encaja de forma natural con los servicios web.

En cuanto al diseño de servicios, mientras que una API es el conjunto de reglas y puntos de contacto que permite que dos programas o módulos se comuniquen entre sí, una API REST es un estilo arquitectónico específico basado en HTTP que expone recursos identificados por URL (como /api/dispositivos) y utiliza métodos estándar (GET, POST, PUT, DELETE) y códigos de estado de forma sin estado (stateless).

Realizar pruebas unitarias con unittest resulta muy útil porque verifica de manera automática y repetible que funciones como cargar, buscar y validar dispositivos respondan bien tanto en casos válidos como en errores o datos inexistentes, usando archivos temporales sin alterar el inventario real. Durante la ejecución de las pruebas, los problemas más comunes se relacionan con rutas relativas al ejecutar desde distintas carpetas, campos faltantes o vacíos, tipos de dato incorrectos o discrepancias entre el resultado esperado y la lógica de la función, lo cual obliga a revisar el mensaje de error y corregir la causa real en lugar de forzar el resultado. Finalmente, comprobar cada función de forma aislada antes de integrarla a una aplicación más grande o a una API REST es conveniente porque detecta fallos temprano en piezas pequeñas, facilita localizar el origen exacto de un error y evita que una falla básica se propague a todo el sistema.
