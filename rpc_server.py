# 3.1)rpc_server.py
from xmlrpc.server import SimpleXMLRPCServer
with SimpleXMLRPCServer(('localhost', 8000)) as s:
    s.register_function(lambda x, y: x + y, 'add')
    s.register_function(lambda x, y: x - y, 'subtract')
    s.register_function(lambda x, y: x * y, 'multiply')
    s.register_function(lambda x, y: "Cannot divide by zero" if y == 0 else x / y, 'divide')
    print("Server is running on port 8000..."); s.serve_forever()
