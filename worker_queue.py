# 2)worker_queue.py
import time, random
from queue import Queue
from threading import Thread

def worker(q, id):
    while (t := q.get()) is not None:
        print(f"Worker {id} processing: {t}"); 
        time.sleep(random.uniform(1, 3)); 
        print(f"\nWorker {id} finished: {t}"); 
        q.task_done()

q = Queue()
[Thread(target=worker, args=(q, i), daemon=True).start() for i in range(2)]
[q.put(f"Task {i}") for i in range(5)]
q.join(); print("All tasks processed.")