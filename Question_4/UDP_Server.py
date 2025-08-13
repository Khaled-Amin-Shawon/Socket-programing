import socket

PORT = 8080
BUFFER_SIZE = 1024

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("0.0.0.0", PORT))

print(f"UDP Server is running on port {PORT}...")

while True:
    # Receive message from client
    data, client_addr = server_socket.recvfrom(BUFFER_SIZE)
    print(f"Client: {data.decode()}")

    # Send reply
    msg = input("You: ")
    server_socket.sendto(msg.encode(), client_addr)
