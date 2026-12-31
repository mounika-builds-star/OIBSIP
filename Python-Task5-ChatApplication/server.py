import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 12345

clients = {}
clients_lock = threading.Lock()


def send_message(client, message):
    try:
        client.sendall(message.encode("utf-8"))
        return True
    except OSError:
        return False


def broadcast(message, sender=None):
    with clients_lock:
        connected_clients = list(clients.keys())

    for client in connected_clients:
        if client != sender:
            if not send_message(client, message):
                remove_client(client)


def remove_client(client):
    with clients_lock:
        name = clients.pop(client, None)

    if name:
        try:
            client.close()
        except OSError:
            pass

        print(f"{name} disconnected.")
        broadcast(f"\n[Server] {name} has left the chat.\n")


def handle_client(client, address):
    name = None

    try:
        client.sendall(b"Enter your name: ")
        name = client.recv(1024).decode("utf-8").strip()

        if not name:
            name = f"User-{address[1]}"

        with clients_lock:
            clients[client] = name

        print(f"{name} connected from {address}.")
        broadcast(f"\n[Server] {name} joined the chat.\n", client)
        send_message(client, "\nWelcome! Type /quit to leave the chat.\n")

        while True:
            data = client.recv(4096)

            if not data:
                break

            message = data.decode("utf-8").strip()

            if message.lower() == "/quit":
                break

            if message:
                timestamp = datetime.now().strftime("%H:%M")
                formatted = f"[{timestamp}] {name}: {message}\n"
                print(formatted, end="")
                broadcast(formatted, client)

    except (ConnectionError, OSError):
        pass
    finally:
        remove_client(client)


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server.bind((HOST, PORT))
        server.listen()

        print(f"ConnectChat server running on {HOST}:{PORT}")
        print("Waiting for clients...")

        while True:
            client, address = server.accept()
            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )
            thread.start()

    except KeyboardInterrupt:
        print("\nServer is shutting down.")
    finally:
        with clients_lock:
            connected = list(clients.keys())

        for client in connected:
            remove_client(client)

        server.close()


if __name__ == "__main__":
    start_server()
