# 3.2)rpc_client.py
import xmlrpc.client
p = xmlrpc.client.ServerProxy("http://localhost:8000")
print("Addition: 10 + 5 =", p.add(10, 5))
print("Subtraction: 10 - 5 =", p.subtract(10, 5))
print("Multiplication: 10 * 5 =", p.multiply(10, 5))
print("Division: 10 / 5 =", p.divide(10, 5))
print("Division by zero: 10 / 0 =", p.divide(10, 0))
