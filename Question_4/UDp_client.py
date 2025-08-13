import socket

SERVER_IP = "127.0.0.1"  # Change to server IP if remote
SERVER_PORT = 8080
BUFFER_SIZE = 1024

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("UDP Client started...")

while True:
    # Send message to server
    msg = input("You: ")
    client_socket.sendto(msg.encode(), (SERVER_IP, SERVER_PORT))

    # Receive reply from server
    data, _ = client_socket.recvfrom(BUFFER_SIZE)
    print(f"Server: {data.decode()}")
