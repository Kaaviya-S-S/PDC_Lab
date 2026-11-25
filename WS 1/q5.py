import threading
import random

# Total students
TOTAL_VOTES = 240
NUM_THREADS = 4

# Generate random votes (1=A, 2=B, 3=C)
votes = [random.randint(1, 3) for _ in range(TOTAL_VOTES)]

# Shared vote counts
count_A = 0
count_B = 0
count_C = 0

# Lock for synchronization
lock = threading.Lock()

def count_votes(start, end):
    global count_A, count_B, count_C
    local_A = local_B = local_C = 0

    for i in range(start, end):
        if votes[i] == 1:
            local_A += 1
        elif votes[i] == 2:
            local_B += 1
        elif votes[i] == 3:
            local_C += 1
            
    # Synchronized update
    with lock:
        count_A += local_A
        count_B += local_B
        count_C += local_C

# Creating threads
threads = []
chunk_size = TOTAL_VOTES // NUM_THREADS
for i in range(NUM_THREADS):
    start = i * chunk_size
    end = (i + 1) * chunk_size
    t = threading.Thread(target=count_votes, args=(start, end))
    threads.append(t)
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Main thread receives final vote counts
print("Final Vote Count:")
print(f"Student A: {count_A}")
print(f"Student B: {count_B}")
print(f"Student C: {count_C}")

# Decide PR (Winner)
if count_A > count_B and count_A > count_C:
    print("PR is Student A")
elif count_B > count_A and count_B > count_C:
    print("PR is Student B")
elif count_C > count_A and count_C > count_B:
    print("PR is Student C")
else:
    print("It's a Tie!")