import socket
import threading

HOST = '127.0.0.1'
PORT = 7000

clients = []  # List of client sockets
nicknames = []  # Corresponding nicknames

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            try:
                client.send(message)
            except:
                client.close()
                remove_client(client)

def remove_client(client):
    if client in clients:
        idx = clients.index(client)
        clients.remove(client)
        nickname = nicknames.pop(idx)
        broadcast(f"{nickname} left the chat.".encode(), client)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            if not message:
                remove_client(client)
                break
            broadcast(message, client)
        except:
            remove_client(client)
            break

def receive_connections():
    while True:
        client, addr = server.accept()
        print(f"Connection from {addr}")

        client.send("NICKNAME".encode())
        nickname = client.recv(1024).decode()

        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname is {nickname}")
        broadcast(f"{nickname} joined the chat!".encode(), client)
        client.send("Connected to server.".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server running on {HOST}:{PORT}")
receive_connections()