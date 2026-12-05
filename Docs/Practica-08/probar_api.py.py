import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:5000"


def peticion(metodo, ruta, datos=None):
    url = f"{BASE}{ruta}"
    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    cabeceras = {"Content-Type": "application/json"} if datos is not None else {}
    req = urllib.request.Request(url, data=cuerpo, headers=cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


print("1. GET / ->", peticion("GET", "/"))
print("2. GET /api/dispositivos ->", peticion("GET", "/api/dispositivos"))
print("3. GET /api/dispositivos/1 ->", peticion("GET", "/api/dispositivos/1"))
print("4. GET /api/dispositivos/999 (404) ->", peticion("GET", "/api/dispositivos/999"))

nuevo = {
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
}
codigo_post, body_post = peticion("POST", "/api/dispositivos", nuevo)
print("5. POST ->", codigo_post, body_post)

id_creado = body_post.get("dispositivo", {}).get("id")
if id_creado:
    actualizado = {
        "nombre": "Router-R3",
        "tipo": "Router",
        "ip": "192.168.1.5",
        "estado": "Inactivo"
    }
    print("6. PUT ->", peticion("PUT", f"/api/dispositivos/{id_creado}", actualizado))
    print("7. DELETE ->", peticion("DELETE", f"/api/dispositivos/{id_creado}"))