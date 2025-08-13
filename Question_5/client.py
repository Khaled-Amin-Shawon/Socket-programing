import socket

SERVER_IP = "127.0.0.1"  # Change to server IP if remote
PORT = 8080

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))
print(f"Connected to server {SERVER_IP}:{PORT}")

try:
    while True:
        msg = input("You: ")
        client_socket.sendall(msg.encode())
        reply = client_socket.recv(1024).decode()
        if not reply:
            break
        print(f"Server: {reply}")
except KeyboardInterrupt:
    print("\nDisconnected from server.")
finally:
    client_socket.close()
