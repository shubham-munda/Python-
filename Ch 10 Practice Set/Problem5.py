#  Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats)
# and get fare information of train running under Indian Railways.

class Train:
    num = 3
    def __init__(self,name,age,sex,berth):
        self.name = name
        self.age = age
        self.sex = sex
        self.berth = berth
    
    def book_tickets(self):
        print("\n\tPlease Confirm the Detail.\n")
        print(f"Name : {self.name}")
        print(f"Age :  {self.age}")
        print(f"Sex :  {self.sex}")
        print(f"Berth :  {self.berth}")

        choice = int(input("\nPlease Type '1' to Proceed or any other key to Exit : "))
        if(choice == 1):
            print("\n\t\tCongrats ! Booking Successfull.\n")
            Train.num = Train.num - 1

    @staticmethod
    def status():
        if(Train.num > 0):
            print(f"\nAvailable Seat :  {Train.num}")
        else:
            print("\nNo Seat Available.")

    @staticmethod
    def fare():
        print("\n\tThe Prices are as Below.")
        print("\nFare for 1AC : '2500'")
        print("Fare for 2AC : '2000'")
        print("Fare for 3AC : '1500'")
        print("Fare for Sleeper : '1000'")
        print("Fare for General : '300'")


def booking():
    print("Plaese Fill the Details for Booking : ")
    name = input("\nEnter Your Name :  ")
    age = int(input("Enter your Age :  "))
    sex = input("Enter Your Sex :  ")
    berth = input("Enter Your Preferred Berth : ")
    booking = Train(name,age,sex,berth)
    booking.book_tickets()

print("\n\t\tWelcome to Train Booking Platform \n")
print("Choose : \n\t1 for Booking \n\t2 for Status Checking\n\t3 for Fare Prices Details")
choice = int(input("\nEnter Your Choice :  "))
if(choice == 1):
    booking()
elif(choice == 2):
    Train.status()
else:
    Train.fare()