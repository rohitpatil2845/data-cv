#5) ring_election.py
class Pro:
    def __init__(self, id):
        self.id = id
        self.act = True

print("No of processes 5")
p = [Pro(i) for i in range(5)]

def max_proc():
    return max((i for i in range(5) if p[i].act), key=lambda x: p[x].id)

print(f"Process no {p[max_proc()].id} fails")
p[max_proc()].act = False
print("Election Initiated by 2")

old = 2
new = 3
while True:
    if p[new].act:
        print(f"Process {p[old].id} pass Election({p[old].id}) to{p[new].id}")
        old = new
    new = (new + 1) % 5
    if new == 2:
        break

coord = max_proc()
print(f"Process {p[coord].id} becomes coordinator")

old = coord
new = (old + 1) % 5
while True:
    if p[new].act:
        print(f"Process {p[old].id} pass Coordinator({p[coord].id}) message to process {p[new].id}")
        old = new
    new = (new + 1) % 5
    if new == coord:
        print("End Of Election ")
        break
