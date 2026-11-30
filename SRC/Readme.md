# Práctica No. 6 — Automatización de Red en Múltiples Topologías con Python

## 1. Nombre y objetivo de la práctica

* **Nombre:** Práctica No. 6 — Automatización de dispositivos de red en distintos escenarios mediante Python y Telnet.
* **Objetivo:** Comprobar que un script de Python puede realizar tareas de configuración y consulta en diferentes topologías de red simuladas en GNS3, reduciendo la intervención manual y favoreciendo la repetibilidad de las operaciones.
* **Compatibilidad con versiones modernas de Python:** Dado que el módulo `telnetlib` fue retirado de la biblioteca estándar de Python a partir de Python 3.13, los scripts se implementaron utilizando la librería estándar `socket` sobre el puerto TCP `23` (Telnet) en un entorno con Python 3.14.7.

---

## 2. Descripción de las tres topologías

Las topologías se construyeron en **GNS3** utilizando dispositivos **Cisco IOSv** (`CiscoIOSv15.9(3)M6`), organizando las capturas de cada escenario en carpetas independientes dentro de `docs/practica-06/`:

* **Topología 1 — Comunicación entre dos routers (`topologia-1/`):**
  * **Dispositivos y enlaces:** Dos routers Cisco IOS conectados entre sí mediante interfaz GigabitEthernet (por ejemplo, `GigabitEthernet0/0`).
  * **Operaciones principales:** Configuración de `hostname` e interfaz de enlace (`ip address`, máscara y `no shutdown`), así como consulta del estado de las interfaces (`show ip interface brief`).
* **Topología 2 — Red LAN (`topologia-2/`):**
  * **Dispositivos y enlaces:** Un router conectado a un switch y al menos un host/PC en el segmento de red local.
  * **Operaciones principales:** Configuración del `hostname` y de la interfaz LAN del router, y consulta de la configuración y estado de red (`show ip interface brief` y `show running-config`).
* **Topología 3 — Interconexión de dos redes (`topologia-3/`):**
  * **Dispositivos y enlaces:** Un router principal conectado a dos segmentos LAN distintos.
  * **Operaciones principales:** Configuración o verificación de las interfaces correspondientes a cada segmento LAN y consulta del estado de interfaces junto con la tabla de rutas (`show ip route`).

---

## 3. Explicación de la función de cada script

Los scripts se ubican en `src/practica_06/` y siguen el flujo de identificar el host/IP, abrir la conexión TCP al puerto `23`, gestionar la autenticación (`usuario`, `contraseña` y `enable`), enviar los comandos de configuración/consulta, imprimir la respuesta recibida y cerrar el socket de forma segura:

* **`src/practica_06/topologia_1_routers.py`:** Se conecta al router de la Topología 1, configura el `hostname` y la dirección IP/estado de la interfaz hacia el otro router, y muestra el resumen del estado de las interfaces (`show ip interface brief`).
* **`src/practica_06/topologia_2_lan.py`:** Se conecta al router de la red LAN en la Topología 2, configura el `hostname` y la interfaz LAN, desactiva la paginación (`terminal length 0`) para lecturas completas y consulta el estado y configuración de la interfaz.
* **`src/practica_06/topologia_3_dos_redes.py`:** Se conecta al router principal de la Topología 3, configura o verifica dos interfaces que atienden los segmentos LAN y consulta tanto el estado de las interfaces como la tabla de rutas (`show ip route`).

---

## 4. Procedimiento de ejecución

1. Abrir el repositorio `automatizacion-redes` en **Visual Studio Code** y verificar que el entorno de Python sea compatible (Python 3.13+ / 3.14 sin depender de `telnetlib`).
2. Iniciar la topología correspondiente en **GNS3** y verificar que los nodos estén encendidos y con conectividad de red hacia la IP configurada en el dispositivo objetivo.
3. Ejecutar el script correspondiente desde la terminal de Visual Studio Code:
   ```powershell
   python src/practica_06/topologia_1_routers.py
   python src/practica_06/topologia_2_lan.py
   python src/practica_06/topologia_3_dos_redes.py
