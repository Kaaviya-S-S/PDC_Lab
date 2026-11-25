import threading
import random
import time

class ReadWriteLock:
    def __init__(self):
        self.readers = 0
        self.writer = False
        self.lock = threading.Lock()
        self.read_cv = threading.Condition(self.lock)
        self.write_cv = threading.Condition(self.lock)

    # Reader entry
    def acquire_read(self):
        with self.lock:
            while self.writer == True:
                self.read_cv.wait()
            self.readers += 1

    # Reader exit
    def release_read(self):
        with self.lock:
            self.readers -= 1
            if self.readers == 0:
                self.write_cv.notify()
    
    # Writer entry
    def acquire_write(self):
        with self.lock:
            while self.writer == 1 or self.readers > 0:
                self.write_cv.wait()
            self.writer = 1

    # Writer exit
    def release_write(self):
        with self.lock:
            self.writer = 0
            self.read_cv.notify_all()
            self.write_cv.notify()

def reader(lock, reader_id):
    lock.acquire_read()
    print(f"Reader {reader_id} is reading")
    time.sleep(1)
    print(f"Reader {reader_id} finished reading")
    lock.release_read()

def writer(lock, writer_id):
    lock.acquire_write()
    print(f"Writer {writer_id} is writing")
    time.sleep(2)
    print(f"Writer {writer_id} finished writing")
    lock.release_write()


if __name__ == "__main__":
    rw_lock = ReadWriteLock()
    threads = []

    for i in range(3):
        threads.append(threading.Thread(target=reader, args=(rw_lock, i)))
    threads.append(threading.Thread(target=writer, args=(rw_lock, 1)))

    for t in threads:
        t.start()

    for t in threads:
        t.join()
