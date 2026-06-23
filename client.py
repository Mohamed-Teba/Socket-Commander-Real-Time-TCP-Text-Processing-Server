import socket

s = socket.socket()
s.connect(("127.0.0.1", 5000))

print("Connected! Type Your Command (e.g. UPPER:hello) \n")

while True:
    msg = input(" → ").strip()
    if msg.upper() == "QUIT":
        s.send("QUIT".encode())
        print("Goodbye !")
        break

    if msg:
        s.send(msg.encode())
        print("Server → ", s.recv(1024).decode("utf-8"))

    print() 

s.close()



