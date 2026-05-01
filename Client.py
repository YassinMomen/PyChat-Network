import socket
import threading
import time
Client_Socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
Client_Socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
host = socket.gethostname()
port = 12345
address = (host, port)
Client_Socket.connect(address)
nick_name = input("Enter your name: ")
def receive_message():

    while True:
        try:
            message = Client_Socket.recv(1024).decode()
            if message=="NICK":
                Client_Socket.sendall(nick_name.encode())
            else:
                print(message)
        except:
            print("Error in receiving message")
            Client_Socket.close()
            break

def write_message():
    while True:
        try:
            message = (input("Enter your message : \n"))
            full_msg=f'{nick_name} : {message}'
            Client_Socket.sendall(full_msg.encode())
            time.sleep(0.1)
        except:
            print("Error in Sending message")
            Client_Socket.close()
            break
receivingThread = threading.Thread(target=receive_message)
receivingThread.start()
sendThread = threading.Thread(target=write_message)
sendThread.start()

