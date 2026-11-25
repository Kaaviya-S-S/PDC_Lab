import threading


class Seat():
    def __init__(self, seatNumber=0, isBooked=False):
       self.seatNumber = seatNumber
       self.isBooked = isBooked

    def getSeatNumber(self):
       return self.seatNumber
  
    def setSeatNumber(self, number):
       self.seatNumber = number
  
    def getIsBooked(self):
       return self.isBooked


    def setIsBooked(self, isBooked):
        self.isBooked = isBooked


class Booking():
    def __init__(self):
       self.list = [Seat(i, False) for i in range(1,101,1)]
       self.lock = threading.Lock()

    def getList(self):
       return self.list

    def setList(self, list):
       self.list = list
    
    def doBooking(self, startingSeat, endingSeat, isBooking):
        with self.lock:
            if isBooking:
                # check if the seats are available
                for i in range(startingSeat-1, endingSeat):
                    if self.list[i].getIsBooked():
                        return False
                # Book seats
                for i in range(startingSeat-1, endingSeat):
                    self.list[i].setIsBooked(True)
                return True #successfully booked
            
            else:
                # check if the seats are booked to cancel
                for i in range(startingSeat-1, endingSeat):
                    if not self.list[i].getIsBooked():
                        return False
                # Cancel seats
                for i in range(startingSeat-1, endingSeat):
                    self.list[i].setIsBooked(False)
                return True #successfully cancelled
    
    def run(self, startingSeat, endingSeat, isBooking):
        success = self.doBooking(startingSeat, endingSeat, isBooking)
        if success:
            if isBooking:
                print(f"The seats {startingSeat}-{endingSeat} are booked")
            else:
                print(f"The seats {startingSeat}-{endingSeat} are cancelled")
        else:
            print("The booking/cancellation cannot be done")
          
class TicketBookingThread(threading.Thread):
    def __init__(self, startingSeat=0, endingSeat=0, isBooking=False, target=None):
        super().__init__()
        self.startingSeat = startingSeat
        self.endingSeat = endingSeat
        self.isBooking = isBooking
        self.target = target
    
    def getStartingSeat(self):
        return self.startingSeat
    def setStartingSeat(self, startingSeat):
        self.startingSeat = startingSeat
    
    def getEndingSeat(self):
        return self.endingSeat
    def setEndingSeat(self, endingSeat):
        self.endingSeat = endingSeat
    
    def isIsBooking(self):
        return self.isBooking
    def setIsBooking(self, isBooking):
        self.isBooking = isBooking

    def run(self):
        # Executes the target's run method with the thread's parameters
        self.target.run(self.startingSeat, self.endingSeat, self.isBooking)

def displaySeats(seats):
    print("The available seats are:")
    for i in range(0, 100, 10):
        row = []
        for j in range(10):
            seat = seats[i + j]
            if seat.getIsBooked():
                row.append("*")
            else:
                row.append(str(seat.getSeatNumber()))
        print(" ".join(row))
    

if __name__ == "__main__":
    booking = Booking()
    displaySeats(booking.getList())
    n = int(input("Enter the number of Bookings:\n"))
    threads = []

    for _ in range(n):
        line = input().strip()
        parts = line.split(",")
        start = int(parts[0])
        end = int(parts[1])
        action = parts[2]
        isBooking = action == "Booking"
        thread = TicketBookingThread(start, end, isBooking, booking)
        threads.append(thread)
        thread.start()

    for t in threads:
        t.join()

    displaySeats(booking.getList())