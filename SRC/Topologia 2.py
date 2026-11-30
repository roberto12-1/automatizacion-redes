import getpass
import socket
import time


def leer_respuesta(sock: socket.socket, espera: float = 0.6, max_lecturas: int = 15) -> str:
    """Lee datos del socket hasta que se agote el tiempo de espera o no haya más datos."""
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
    """Envía un comando al dispositivo por Telnet."""
    sock.sendall((comando + "\r\n").encode("utf-8"))
    return leer_respuesta(sock, espera=espera)


def main() -> None:
    host = input("Dirección IP del router LAN (Topología 2): ").strip()
    puerto = 23
    usuario = input("Usuario Telnet: ").strip()
    password = getpass.getpass("Contraseña Telnet: ")
    enable_pass = getpass.getpass("Contraseña enable (dejar vacío si no aplica): ")

    hostname_lan = input("Nuevo hostname [R-LAN-TOP2]: ").strip() or "R-LAN-TOP2"
    interfaz_lan = input("Interfaz LAN [GigabitEthernet0/1]: ").strip() or "GigabitEthernet0/1"
    ip_lan = input("IP y máscara LAN '<IP> <MASCARA>' [192.168.10.1 255.255.255.0]: ").strip() or "192.168.10.1 255.255.255.0"

    comandos = [
        "configure terminal",
        f"hostname {hostname_lan}",
        f"interface {interfaz_lan}",
        f"ip address {ip_lan}",
        "no shutdown",
        "exit",
        "end",
        "terminal length 0",
        "show ip interface brief",
        f"show running-config interface {interfaz_lan}",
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
            salida = enviar_comando(sock, cmd, espera=0.9 if cmd.startswith("show") else 0.5)
            print(salida)

    print("Conexión cerrada correctamente.")


if __name__ == "__main__":
    main()