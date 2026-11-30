import getpass
import socket
import time


def leer_respuesta(sock: socket.socket, espera: float = 0.6, max_lecturas: int = 12) -> str:
    """Lee datos del socket hasta que deje de llegar salida o alcance el límite."""
    sock.settimeout(1.5)
    chunks: list[str] = []
    for _ in range(max_lecturas):
        time.sleep(espera)
        try:
            data = sock.recv(4096)
            if not data:
                break
            chunks.append(data.decode("utf-8", errors="ignore"))
        except socket.timeout:
            break
    return "".join(chunks)


def enviar_comando(sock: socket.socket, comando: str, espera: float = 0.6) -> str:
    """Envía un comando por Telnet y devuelve la respuesta recibida."""
    sock.sendall((comando + "\r\n").encode("utf-8"))
    return leer_respuesta(sock, espera=espera)


def main() -> None:
    host = input("Dirección IP del router (Topología 1): ").strip()
    puerto = 23
    usuario = input("Usuario Telnet: ").strip()
    password = getpass.getpass("Contraseña Telnet: ")
    enable_pass = getpass.getpass("Contraseña enable (dejar vacío si no aplica): ")

    nuevo_hostname = input("Nuevo hostname [R1-TOP1]: ").strip() or "R1-TOP1"
    interfaz = input("Interfaz hacia el otro router [GigabitEthernet0/0]: ").strip() or "GigabitEthernet0/0"
    ip_interfaz = input("IP e interfaz en formato '<IP> <MASCARA>' [10.10.12.1 255.255.255.252]: ").strip() or "10.10.12.1 255.255.255.252"

    comandos = [
        "configure terminal",
        f"hostname {nuevo_hostname}",
        f"interface {interfaz}",
        f"ip address {ip_interfaz}",
        "no shutdown",
        "exit",
        "end",
        "show ip interface brief",
    ]

    print(f"\nConectando a {host}:{puerto}...")
    with socket.create_connection((host, puerto), timeout=5) as sock:
        banner = leer_respuesta(sock, espera=0.8)
        if banner:
            print(banner)

        if usuario:
            print(enviar_comando(sock, usuario, espera=0.5))
        if password:
            print(enviar_comando(sock, password, espera=0.7))

        if enable_pass:
            print(enviar_comando(sock, "enable", espera=0.5))
            print(enviar_comando(sock, enable_pass, espera=0.7))

        for cmd in comandos:
            print(f"\n--- Ejecutando: {cmd} ---")
            salida = enviar_comando(sock, cmd, espera=0.8 if cmd.startswith("show") else 0.5)
            print(salida)

    print("Conexión cerrada correctamente.")


if __name__ == "__main__":
    main()