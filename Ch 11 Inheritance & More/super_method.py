# 1st Method of using Super Method 
class Parent:
    def show(self):
        print("This is MacBOOK")

class Child(Parent):
    def show(self):
        print("This is SAMSUNG S25 Ultra")
        super().show()

obj = Child()
obj.show()

# 2nd Method of using Super Method
class Parent:
    def __init__(self,name,roll_no):
        self.naam = name 
        self.roll = roll_no
        print(f"Name : {self.naam}\nRoll No : {self.roll}")

class Child(Parent):
    def __init__(self,name,roll_no,course,money):
        super().__init__(name,roll_no)
        self.course = course
        self.money = money
        print(f"Course : {self.course} \nMoney : {self.money}")


obj = Child("Shubham",2189,"CSE","10cr")
