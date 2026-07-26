import socket
import threading
from datetime import datetime


HOST = "127.0.0.1"
PORT = 5000


clients = []


def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                client.close()
                clients.remove(client)


def handle_client(client_socket, address):

    print(f"Connected: {address}")

    while True:
        try:
            message = client_socket.recv(1024)

            if not message:
                break

            time = datetime.now().strftime("%H:%M")

            final_message = f"[{time}] {message.decode()}"

            print(final_message)

            broadcast(
                final_message.encode(),
                client_socket
            )

        except:
            break


    print(f"Disconnected: {address}")

    clients.remove(client_socket)
    client_socket.close()



server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)


server.bind((HOST, PORT))

server.listen()


print("Server started...")
print("Waiting for connections...")


while True:

    client_socket, address = server.accept()

    clients.append(client_socket)


    thread = threading.Thread(
        target=handle_client,
        args=(client_socket,address)
    )

    thread.start()