import getpass
import socket
import time


def leer_respuesta(sock: socket.socket, espera: float = 0.6, max_lecturas: int = 15) -> str:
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
    """Envía un comando por Telnet y retorna la respuesta."""
    sock.sendall((comando + "\r\n").encode("utf-8"))
    return leer_respuesta(sock, espera=espera)


def main() -> None:
    host = input("Dirección IP del router principal (Topología 3): ").strip()
    puerto = 23
    usuario = input("Usuario Telnet: ").strip()
    password = getpass.getpass("Contraseña Telnet: ")
    enable_pass = getpass.getpass("Contraseña enable (dejar vacío si no aplica): ")

    hostname_core = input("Nuevo hostname [R-CORE-TOP3]: ").strip() or "R-CORE-TOP3"
    lan1_if = input("Interfaz LAN 1 [GigabitEthernet0/1]: ").strip() or "GigabitEthernet0/1"
    lan1_ip = input("IP y máscara LAN 1 '<IP> <MASCARA>' [192.168.20.1 255.255.255.0]: ").strip() or "192.168.20.1 255.255.255.0"

    lan2_if = input("Interfaz LAN 2 [GigabitEthernet0/2]: ").strip() or "GigabitEthernet0/2"
    lan2_ip = input("IP y máscara LAN 2 '<IP> <MASCARA>' [192.168.30.1 255.255.255.0]: ").strip() or "192.168.30.1 255.255.255.0"

    comandos = [
        "configure terminal",
        f"hostname {hostname_core}",
        f"interface {lan1_if}",
        f"ip address {lan1_ip}",
        "no shutdown",
        "exit",
        f"interface {lan2_if}",
        f"ip address {lan2_ip}",
        "no shutdown",
        "exit",
        "end",
        "terminal length 0",
        "show ip interface brief",
        "show ip route",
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