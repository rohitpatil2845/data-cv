#1) round_robin_load_balancer.py
from itertools import cycle
servers = input("Enter the server names: ").split(',')
server_cycle = cycle(servers)
for i in range(11):
    print(f"Request {i+1} is handled by {next(server_cycle)}")
