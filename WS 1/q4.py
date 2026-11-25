import threading

class User:
    def __init__(self, userName=None, mobileNumber=None):
        self.userName = userName
        self.mobileNumber = mobileNumber
    
    def getUserName(self):
        return self.userName
    
    def setUserName(self, userName):
        self.userName = userName
    
    def getMobileNumber(self):
        return self.mobileNumber
    
    def setMobileNumber(self, mobileNumber):
        self.mobileNumber = mobileNumber
    
    
class UserBO(threading.Thread):
    message = []            # static list
    lock = threading.Lock() # for synchronization

    def __init__(self, userList):
        super().__init__()
        self.userList = userList

    def run(self):
        with UserBO.lock:   # synchronized block
            for user in self.userList:
                msg = (
                    f'The message is sent to the user "{user.getUserName()}" '
                    f'at the mobile number "{user.getMobileNumber()}"'
                )
                UserBO.message.append(msg)

n = int(input("Enter the number of users: "))
users_per_thread = int(input("Enter the number of users per thread: "))
users = []
print("Enter the user details")
for _ in range(n):
    name, mobile = input().split(',')
    user = User(name.strip(), mobile.strip())
    users.append(user)

threads = []
for i in range(0, n, users_per_thread):
    user_sublist = users[i:i + users_per_thread]
    thread = UserBO(user_sublist)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

for msg in UserBO.message:
    print(msg, end=' ')