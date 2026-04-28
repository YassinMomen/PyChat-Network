import threading 
import socket
host = socket.gethostname()
port = 8888
server_address = (host, port)

server= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(server_address)
server.listen(50)
clients=[]
nickNames=[]

def handle():
    while True :
        client,address=server.accept()
        client.send('NICK'.encode())
        nickName=client.recv(1024).decode()
        clients.append(client)
        nickNames.append(nickName)
        message_welcome=f'{nickName} Join the chat room'

        broadCast(message_welcome)
        reciveThread=threading.Thread(target=recive,args=(client,))
        reciveThread.start()

def broadCast(msg):
    for cli in clients:
        cli.send(msg.encode())
    return

def recive(cli):
    while True :
        try:
            msg = cli.recv(1024).decode()
           # print(f"server received: {msg}")
            broadCast(msg) 
        except:
            index = clients.index(cli)
            name = nickNames[index]
            clients.remove(cli)
            nickNames.pop(index) 
            cli.close()
            broadCast(f'{name} left the chat!')
            break

handle()
