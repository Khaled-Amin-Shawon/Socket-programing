import socket
import threading

HOST = '127.0.0.1'
PORT = 7000

nickname = input("Choose a nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if message == "NICKNAME":
                client.send(nickname.encode())
            else:
                print(message)
        except:
            print("Disconnected from server.")
            client.close()
            break

def write():
    while True:
        msg = input()
        if msg.lower() == "exit":
            client.close()
            break
        client.send(f"{nickname}: {msg}".encode())

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()