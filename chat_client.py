#10.2) chat_client.py
import socket, threading
def recv(cs):
    while True:
        try:
            msg = cs.recv(1024).decode('utf-8')
            if not msg: break
            print(f"\n{msg}")
        except: break

cs = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cs.connect(('127.0.0.1', 12345))
threading.Thread(target=recv, args=(cs,), daemon=True).start()
while (msg := input()).lower() != "exit":
    cs.send(msg.encode('utf-8'))
cs.close()
