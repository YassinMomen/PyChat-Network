import socket
import threading

host = socket.gethostname()
port = 8888
server_address = (host, port)

Client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
Client.connect(server_address)

nickName = ''

def receive():
    global nickName
    while True:
        try:
            msg = Client.recv(1024).decode()
            if msg == 'NICK':
                nickName = input('Enter your name: ')
                Client.sendall(nickName.encode())
            else:
                print(msg)
        except:
            print('Error: Connection closed.')
            Client.close()
            break

def write():
    while True:
        if nickName != '':
            try:
                user_input = input("") 
                message = f'{nickName}: {user_input}' 
                Client.sendall(message.encode())
            except:
                Client.close()
                break 

reciveThread = threading.Thread(target=receive)
reciveThread.start()

writeThread = threading.Thread(target=write)
writeThread.start()
