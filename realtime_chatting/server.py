import socket
import threading

HOST = '127.0.0.1'
PORT = 6000


def receive_messages(connection: socket.socket, stop_event: threading.Event) -> None:
    try:
        while not stop_event.is_set():
            data = connection.recv(1024)
            if not data:
                print("Client disconnected.")
                stop_event.set()
                break
            message = data.decode()
            if message.lower() == "exit":
                print("Client requested to close the chat.")
                stop_event.set()
                break
            print(f"Client: {message}")
    except (ConnectionResetError, OSError):
        stop_event.set()


def send_from_main_thread(connection: socket.socket, stop_event: threading.Event) -> None:
    while not stop_event.is_set():
        try:
            msg = input("You: ")
        except EOFError:
            msg = "exit"

        if not msg:
            continue

        try:
            connection.sendall(msg.encode())
        except (BrokenPipeError, ConnectionResetError, OSError):
            stop_event.set()
            break

        if msg.lower() == "exit":
            print("Closing connection.")
            stop_event.set()
            break


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"Server listening on {HOST}:{PORT}")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Connected by {addr}")

            stop_event = threading.Event()
            receiver = threading.Thread(target=receive_messages, args=(conn, stop_event), daemon=True)
            receiver.start()

            try:
                send_from_main_thread(conn, stop_event)
            except KeyboardInterrupt:
                stop_event.set()

    print("Server shutdown.")


if __name__ == "__main__":
    main()
