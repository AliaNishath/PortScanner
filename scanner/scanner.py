import socket
import threading
from scanner.display import add_result

results = []
lock = threading.Lock()


def scan_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            # Detect service
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "Unknown"

            # Banner grabbing
            try:
                if service in ["http", "https"]:
                    sock.send(b"HEAD / HTTP/1.1\r\nHost: localhost\r\n\r\n")

                banner = sock.recv(1024).decode(errors="ignore").strip()

                if banner:
                    banner = banner.split("\n")[0]
                else:
                    banner = "No Banner"

            except Exception:
                banner = "No Banner"

            # Store results safely
            data = {
                "port": port,
                "service": service,
                "banner": banner,
            }

            with lock:
                results.append(data)

            add_result(port, service, banner)

    except Exception:
        pass

    finally:
        sock.close()