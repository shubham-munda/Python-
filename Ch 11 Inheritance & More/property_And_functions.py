#Example of using Property
# Property helps a method to act like a variable instead of function calling like below example we write 
# a.get_area instead of a.getarea().
class area:
    def __init__(self,radius):
        self.radius = radius

    @property  
    def get_area(self):
        return 3.14*self.radius*self.radius

a = area(7)
print(a.get_area)

#example of function 
class student():
    def __init__(self):
        self._marks = 0 

    @property #This is getter
    def marks(self):
        return self._marks
    
    @marks.setter #This is Setter
    def marks(self,value):
        if (0 <= value <= 100):
            self._marks = value
        else:
            print("Invalid Marks !")


obj = student()
obj.marks = 85
print(obj.marks)