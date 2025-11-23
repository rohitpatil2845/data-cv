#9) critical_section.py
import time, msvcrt, os
cs, pro, t1 = 0, 0, time.time() - 5
os.system('cls')
print("Press a key (except q) to enter a process: \nPress q at any time to exit")
while (key := msvcrt.getch().decode('utf-8') if msvcrt.kbhit() else 'a') != 'q':
    if key != 'a':
        if cs and (time.time() - t1) > 5:
            print(f"Process {pro - 1} exited critical section.")
            cs = 0
        if cs == 0:
            print(f"Process {pro} entered critical section.")
            cs, pro, t1 = 1, pro + 1, time.time()
        else:
            print("Error: Another process is currently executing!")