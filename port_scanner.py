import socket

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((ip, port))

        if result == 0:
            print(f"Porta {port} está ABERTA")

        sock.close()

    except:
        pass


def main():
    ip = input("Digite o IP para escanear: ")

    print(f"\nEscaneando {ip}...\n")

    for port in range(1, 1025):
        scan_port(ip, port)


if __name__ == "__main__":
    main()
