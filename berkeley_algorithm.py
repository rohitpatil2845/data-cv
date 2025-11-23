# 8) clock berkeley_algorithm.py
from datetime import datetime

st, t1, t2 = input("Enter Server Time (mm:ss): "), input("Enter Client 1 Time (mm:ss): "), input("Enter Client 2 Time (mm:ss): ")
print(f"Server Clock   = {st}\nClienr Clock1  = {t1}\nClienr Clock2  = {t2}")

s = lambda t: datetime.strptime(t, "%M:%S").minute * 60 + datetime.strptime(t, "%M:%S").second
ss, t1s, t2s = s(st), s(t1), s(t2)
st1, st2 = t1s - ss, t2s - ss

print(f"t1 - s = {st1}\nt1 - s = {st2}\n (st1 + st2) / 2 = {(st1 + st2) // 2}")

avg = (st1 + st2) // 2
adj1, adj2 = avg - st1, avg - st2
sync = avg + ss

print(f" t1 adjustment = {adj1}\n t2 adjustment = {adj2}")
print(f" Synchronized Server Clock = {sync // 60:02d}:{sync % 60:02d}")
print(f" Synchronized Client1 Clock = {(t1s + adj1) // 60:02d}:{(t1s + adj1) % 60:02d}")
print(f" Synchronized Client2 Clock = {(t2s + adj2) // 60:02d}:{(t2s + adj2) % 60:02d}")
