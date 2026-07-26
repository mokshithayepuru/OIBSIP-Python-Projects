import socket
import threading


HOST = "127.0.0.1"
PORT = 5000


name = input("Enter your name: ")


client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)


client.connect(
    (HOST,PORT)
)



def receive_messages():

    while True:
        try:
            message = client.recv(1024)

            print(
                message.decode()
            )

        except:
            print("Disconnected from server")
            break



thread = threading.Thread(
    target=receive_messages
)

thread.start()



while True:

    message = input()

    final_message = (
        name + ": " + message
    )

    client.send(
        final_message.encode()
    )