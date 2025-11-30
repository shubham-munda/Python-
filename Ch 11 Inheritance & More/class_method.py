#class Method
class student:
    count = 0

    def __init__(self,name):
        self.naam = name
        student.count += 1

    @classmethod 
    def display(cls):
        print(f"Total student :  {cls.count}")

obj = student("Shubham")
obj2 = student("Rakesh")
student.display()

