import socket
import threading

clients = []
nicknames=[]
def broadcast(message):
    for client in clients:
        client.send(message)

def handel_client(client):
    while True:
        try:
            msg=client.recv(1024)
            broadcast(msg)
        except:
            index=clients.index(client)
            clients.remove(client)
            client.close()
            nickname=nicknames[index]
            broadcast(f"{nickname} left the chat".encode('utf-8'))
            nicknames.remove(nickname)
            break

serv_sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host=socket.gethostname()
port=5000
serv_addr=(host,port)
serv_sock.bind(serv_addr)
serv_sock.listen(5)
while True:
    conn,addr=serv_sock.accept()
    conn.sendall("NICK".encode('utf-8'))
    nickname=conn.recv(1024).decode('utf-8')
    nicknames.append(nickname)
    clients.append(conn)
    print(f" Nickname is  {nickname}")
    broadcast(f"{nickname} joined the chat".encode('utf-8'))

    thread=threading.Thread(target=handel_client,args=(conn,))
    thread.start()
    print(f"[ACTIVE CONNECTIONS] {threading.active_count() -1}")









