# 7)name_resolver.py
records = {"example.com": "33.423.243.24", "openai.com": "12.233.32.44", "google.com": "54.234.678.98"}
cache = {}

def resolve(hostname):
    if hostname not in cache:
        cache[hostname] = records.get(hostname)
    return cache[hostname]

for h in ["example.com", "openai.com", "google.com", "not_exist.com"]:
    ip = resolve(h)
    print(f"{h} ->resolves to--> {ip}" if ip else f"{h} does not exist")
