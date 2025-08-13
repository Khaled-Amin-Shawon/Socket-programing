import socket
import datetime

# Server configuration
HOST = '127.0.0.1'  # Localhost
PORT = 5000         # Port to listen on

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Server listening on {HOST}:{PORT}...")

while True:
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    # Receive request from client
    request = conn.recv(1024).decode()
    if request.lower() == "time":
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.sendall(current_time.encode())
    else:
        conn.sendall(b"Invalid request. Send 'time' to get date & time.")

    conn.close()
