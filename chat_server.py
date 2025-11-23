#10.1) chat_server.py
import socket, threading
def handle(cs, cl):
    while True:
        try:
            msg = cs.recv(1024).decode('utf-8')
            if not msg: break
            print(f"Received: {msg}")
            [c.send(msg.encode('utf-8')) for c in cl if c != cs]
        except: break
    cs.close()
    cl.remove(cs)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('0.0.0.0', 12345))
s.listen(5)
print("Server started. waiting for clients...")
cl = []
while True:
    cs, a = s.accept()
    print(f"Client {a} connected.")
    cl.append(cs)
    threading.Thread(target=handle, args=(cs, cl), daemon=True).start()
