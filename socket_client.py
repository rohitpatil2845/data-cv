# 4.1)socket_client.py
import socket
s = socket.socket()
s.connect(('localhost', 6666))
s.send(int(input("Enter 1st no: ")).to_bytes(4, 'big'))
s.send(int(input("Enter 2nd no: ")).to_bytes(4, 'big'))
s.close()
