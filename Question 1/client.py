import socket

# Server configuration
HOST = '127.0.0.1'  # Server IP
PORT = 5000         # Server port

# Create socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# Send request for date & time
client_socket.sendall(b"time")

# Receive and display response
response = client_socket.recv(1024).decode()
print("Server response:", response)

client_socket.close()
