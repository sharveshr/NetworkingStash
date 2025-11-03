import argparse
import socket
import threading


def handle_client(connection: socket.socket, client_address: tuple[str, int]) -> None:
    """Echo back any data received from a connected client until they disconnect."""
    print(f"[server] handling connection from {client_address}")
    with connection:
        for data in iter(lambda: connection.recv(1024), b""):
            print(f"[server] received from {client_address}: {data!r}")
            connection.sendall(data)
    print(f"[server] connection closed: {client_address}")


def run_server(host: str = "127.0.0.1", port: int = 65432) -> None:
    """Run a simple multi-client TCP echo server."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen()
        print(f"[server] listening on {host}:{port} (Ctrl+C to stop)")

        try:
            while True:
                connection, client_address = server_socket.accept()
                print(f"[server] client connected: {client_address}")
                client_thread = threading.Thread(
                    target=handle_client, args=(connection, client_address), daemon=True
                )
                client_thread.start()
        except KeyboardInterrupt:
            print("\n[server] shutting down...")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP echo server")
    parser.add_argument("--host", default="127.0.0.1", help="Host/IP to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=65432, help="Port to bind (default: 65432)")
    args = parser.parse_args()
    run_server(args.host, args.port)


