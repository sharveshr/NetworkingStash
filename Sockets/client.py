import argparse
import socket


def run_client(host: str = "127.0.0.1", port: int = 65432) -> None:
    """Connect to the echo server, send user input, print echoed responses."""
    with socket.create_connection((host, port)) as client_socket:
        print(f"[client] connected to {host}:{port}")
        print("[client] type messages and press Enter. Type 'quit' to exit.\n")

        while True:
            message = input("> ")
            if message.strip().lower() in {"quit", "exit"}:
                print("[client] goodbye")
                break

            if not message:
                continue

            client_socket.sendall(message.encode("utf-8"))
            data = client_socket.recv(1024)
            if not data:
                print("[client] server closed the connection")
                break

            print(f"echo: {data.decode('utf-8', errors='replace')}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP echo client")
    parser.add_argument("--host", default="127.0.0.1", help="Server host/IP (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=65432, help="Server port (default: 65432)")
    args = parser.parse_args()
    run_client(args.host, args.port)


