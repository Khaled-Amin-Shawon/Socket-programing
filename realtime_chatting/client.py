import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 6000


def receive_messages(sock: socket.socket, stop_event: threading.Event) -> None:
    try:
        while not stop_event.is_set():
            data = sock.recv(1024)
            if not data:
                print("Server disconnected.")
                stop_event.set()
                break
            message = data.decode()
            if message.lower() == "exit":
                print("Server requested to close the chat.")
                stop_event.set()
                break
            print(f"Server: {message}")
    except (ConnectionResetError, OSError):
        stop_event.set()


def send_from_main_thread(sock: socket.socket, stop_event: threading.Event) -> None:
    while not stop_event.is_set():
        try:
            msg = input("You: ")
        except EOFError:
            msg = "exit"

        if not msg:
            continue

        try:
            sock.sendall(msg.encode())
        except (BrokenPipeError, ConnectionResetError, OSError):
            stop_event.set()
            break

        if msg.lower() == "exit":
            print("Disconnected from server.")
            stop_event.set()
            break


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        # Retry connect instead of crashing when server isn't up yet
        max_attempts = 30
        for attempt in range(1, max_attempts + 1):
            try:
                client_socket.connect((HOST, PORT))
                break
            except (ConnectionRefusedError, OSError):
                if attempt == max_attempts:
                    print("Unable to connect to server after multiple attempts. Exiting.")
                    return
                print(f"Server not available, retrying ({attempt}/{max_attempts})...")
                time.sleep(1.0)

        stop_event = threading.Event()
        receiver = threading.Thread(target=receive_messages, args=(client_socket, stop_event), daemon=True)
        receiver.start()

        try:
            send_from_main_thread(client_socket, stop_event)
        except KeyboardInterrupt:
            stop_event.set()

    print("Client closed.")


if __name__ == "__main__":
    main()
