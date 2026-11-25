import threading
import random
import time

class Account:
   def __init__(self):
       self.balance = 0.0
       self.condition = threading.Condition()  # for synchronization
  
   def deposit(self, amount):
       with self.condition:
           self.balance += amount
           print(f"Deposited {amount:.2f}, Balance: {self.balance:.2f}")
           self.condition.notify_all()
      
   def withdraw(self, amount):
       with self.condition:
           while (self.balance < amount):
               print(f"Insufficient balance for withdrawal of {amount:.2f}. Waiting...")
               self.condition.wait()
           self.balance -= amount
           print(f"Withdrawed {amount:.2f}, Balance: {self.balance:.2f}")
  
   def getBalance(self):
       return self.balance


class Depositor(threading.Thread):
   def __init__(self, account):
       super().__init__()
       self.account = account
  
   def run(self):
       for _ in range(10):
           amount = random.uniform(0,100) #random deposit
           self.account.deposit(amount)
           time.sleep(0.1) #simulate delay


class Withdrawer(threading.Thread):
   def __init__(self, account):
       super().__init__()
       self.account = account
  
   def run(self):
       for _ in range(10):
           amount = random.uniform(0, 100) # Random withdrawal amount
           self.account.withdraw(amount)
           time.sleep(0.1) # Simulate delay


def main():
   account = Account() # Initial balance is 0

   depositor = Depositor(account)
   withdrawer = Withdrawer(account)

   depositor.start()
   withdrawer.start()

   depositor.join()
   withdrawer.join()

   print(f"Final Balance: {account.getBalance():.2f}")


if __name__ == "__main__":
   main()
