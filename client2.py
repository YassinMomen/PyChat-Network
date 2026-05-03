import socket
import threading
hostname = socket.gethostname()
port = 12346
serv_add = (hostname,port)
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(serv_add)
nickname = input("Enter Your Name:")

def recive():
    while True:
        try:
            msg = client.recv(1024)
            if msg == "Nick":
                client.send(nickname.encode())
            else:
                print(msg.decode())
        except:
            print("Reciving Error ")
            client.close()
            break
def send():
    while True:
        try:
            msg = nickname + " :" + input()
            client.sendall(msg.encode())
        except:
            print("Send Error")
ReciveFun = threading.Thread(target=recive)
ReciveFun.start()
SendFun = threading.Thread(target=send)
SendFun.start()