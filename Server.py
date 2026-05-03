import socket
import threading
hostname = socket.gethostname()
port = 12346
serv_add = (hostname,port)
sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
sock.bind(serv_add)
sock.listen()
clients = []
nicknames = []
def broadcast(message):
    for cli in clients:
        cli.send(message.encode())
    return

def Start():
    while True:
        cli,add = sock.accept()
        cli.send("Nick".encode())
        nickname = cli.recv(1024).decode()
        nicknames.append(nickname)
        clients.append(cli)
        broadcast(nickname + " Join To Chat Room")
        thread = threading.Thread(target=recive,args=(cli,))
        thread.start()
def recive(cli):
    while True:
        try:
            msg = cli.recv(1024)
            broadcast(msg.decode())
        except:
            print("Error Occur")
            index = clients.index(cli)
            nickname = nicknames[index]
            clients.remove(cli)
            broadcast(nickname + " Left The Chat Room")
            nicknames.remove(nickname)
            break
print("Server Wating")
Start()