import socket
import threading
from datetime import datetime

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000
client_counter = 0
lock = threading.Lock()
log_file = "server_log.txt"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((SERVER_HOST, SERVER_PORT))
server.listen()

print("Server Running on Port 5000. Still Waiting For Clients ... \n")

def log(msg):
    print(msg)

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {msg} \n")


def handle_client(conn, addr):
    global client_counter

    with lock:
        client_counter += 1
        name = f"Client{client_counter}"

    log(f"{name} Connected From {addr[0]}:{addr[1]} \n")

    while True:
        try:
            data = conn.recv(1024).decode("utf-8").strip()
            if not data or data.upper() == "QUIT":
                log(f"{name} DisConnected \n")
                break

            log(f"{name} → {data}")

            if ":" not in data:
                response = "ERROR: Type Your Command (e.g. UPPER:hello) \n"
            else:
                cmd, text = data.split(":", 1)
                cmd = cmd.strip().upper()
                text = text.strip()

                if cmd == "UPPER":
                    response = text.upper()
                elif cmd == "LOWER":
                    response = text.lower()
                elif cmd == "REVERSE":
                    response = text[::-1]
                elif cmd == "COUNT":
                    response = str(len(text))
                elif cmd == "VOWELS":
                    response = str(sum(1 for c in text.lower() if c in "aeiou"))
                elif cmd == "TIME":
                    response = datetime.now().strftime("%H:%M:%S")
                elif cmd == "DATE":
                    response = datetime.now().strftime("%Y-%m-%d")
                else:
                    response = "ERROR: Unknown Command \n"

            conn.send(response.encode("utf-8"))
            log(f"Sent to {name} → {response}")

        except:
            log(f"{name} DisConnected Unexpectedly \n")
            break

    conn.close()

while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


