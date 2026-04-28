import socket
import threading

nickname=input("enter your nickname: ")
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host=socket.gethostname()
port=5000
client_addr=(host,port)
client.connect(client_addr)
def receive() :
    while True:
        try :
            msg=client.recv(1024).decode()
            if msg == "NICK" :
                client.sendall(nickname.encode('utf-8'))
            else :
                print(msg)
        except:
            print("connection closed error")
            client.close()
            break

def write() :
    while True:

        msg=f"{nickname}: {input('')}\n"
        client.sendall(msg.encode('utf-8'))

receive_thread=threading.Thread(target=receive)
receive_thread.start()
write_thread=threading.Thread(target=write)
write_thread.start()
