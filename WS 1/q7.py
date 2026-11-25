import threading
import random
import time


class Stock():
   def __init__(self):
       self.stock = 0
       self.condition = threading.Condition()
  
   def addStock(self, st):
       with self.condition:
           self.stock += st
           print(f"Added :{st}, Remaining stock: {self.stock:.2f}")
           self.condition.notify_all() 
  
   def getStock(self, st):
       with self.condition:
           while self.stock < st:
               print(f"Insufficient stocks to retrieve for {st}. Waiting...")
               self.condition.wait()
           self.stock -= st
           print(f"Retrieved :{st}, Remaining stock: {self.stock:.2f}")
           self.condition.notify_all() 
  
   def get_remaining_stocks(self):
       return self.stock


class Producer(threading.Thread):
   def __init__(self, stock):
       super().__init__()
       self.stock = stock
  
   def run(self):
       for _ in range(10):
           st = random.randint(0,100) #random deposit
           self.stock.addStock(st)
           time.sleep(0.1) #simulate delay


class Consumer(threading.Thread):
   def __init__(self, stock):
       super().__init__()
       self.stock = stock
  
   def run(self):
       for _ in range(10):
           st = random.randint(0,100) #random deposit
           self.stock.getStock(st)
           time.sleep(0.1) #simulate delay


def main():
   stock = Stock() # Initial stock is 0

   producer = Producer(stock)
   consumer = Consumer(stock)

   producer.start()
   consumer.start()

   producer.join()
   consumer.join()

   print(f"Final Stocks: {stock.get_remaining_stocks():.2f}")


if __name__ == "__main__":
   main()
