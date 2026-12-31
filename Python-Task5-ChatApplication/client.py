import socket
import threading

HOST = "127.0.0.1"
PORT = 12345


def receive_messages(client):
    while True:
        try:
            message = client.recv(4096)

            if not message:
                print("\nServer disconnected.")
                break

            print(message.decode("utf-8"), end="", flush=True)

        except OSError:
            break


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        # Receive the name prompt from the server
        prompt = client.recv(1024).decode("utf-8")
        name = input(prompt).strip()

        if not name:
            name = "Guest"

        client.sendall(name.encode("utf-8"))

        print("\nConnected to ConnectChat!")
        print("Type your messages below.")
        print("Enter /quit to leave the chat.\n")

        # Start a separate thread to receive messages
        receive_thread = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )
        receive_thread.start()

        while True:
            message = input()

            if not message.strip():
                continue

            client.sendall(message.encode("utf-8"))

            if message.strip().lower() == "/quit":
                break

    except ConnectionRefusedError:
        print("Could not connect. Please start the server first.")

    except OSError as error:
        print("Connection error:", error)

    finally:
        client.close()
        print("\nYou have left ConnectChat.")


if __name__ == "__main__":
    start_client()
