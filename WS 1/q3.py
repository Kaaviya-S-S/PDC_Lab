import threading

class FrequencyCounter(threading.Thread):
    def __init__(self, text, counter_id):
        super().__init__()
        self.text = text
        self.counter_id = counter_id
        self.freq = {}

    def run(self):   # Thread executes this
        for char in self.text:
            if char != " ":
                self.freq[char] = self.freq.get(char, 0) + 1


n = int(input("Enter number of counters: "))
threads = []

for i in range(1, n + 1):
    text = input(f"Enter text for counter {i} : ")
    thread = FrequencyCounter(text, i)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("\nResult :")
for thread in threads:
    print(f"Counter {thread.counter_id} Result:")
    sorted_freq = sorted(thread.freq.items())
    result = ' '.join([f"{k}:{v}" for k, v in sorted_freq])
    print(result)
