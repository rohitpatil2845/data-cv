# 4.2)socket_server.py
import socket
s = socket.socket()
s.bind(('localhost', 6666))
s.listen(1)
print("Server waiting for connection...")
c, _ = s.accept()
print(int.from_bytes(c.recv(4), 'big') + int.from_bytes(c.recv(4), 'big'))
c.close(); s.close()
