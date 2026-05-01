import socket
import threading

ser = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ser.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
port = 12345
host = socket.gethostname()
add = (host, port)
ser.bind(add)
ser.listen(100)
client_names = []
clients = []
def broadcast(msg):
    for client in clients:
        client.send(msg.encode())

def client_handler(client):
    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break
            broadcast(msg)
        except:
            idx = clients.index(client)
            client.close()
            clients.remove(client)

            broadcast(f'{client_names[idx]} left the chat')
            client_names.remove(client_names[idx])
            break

def receive() :
    while True:
        conn,add=ser.accept()
        conn.sendall('NICK'.encode())
        nick_name=conn.recv(1024).decode()
        clients.append(conn)
        client_names.append(nick_name)
        broadcast(f'{nick_name} joined Chat \n')
        client_thread = threading.Thread(target=client_handler,args=(conn,))
        client_thread.start()
receive()



