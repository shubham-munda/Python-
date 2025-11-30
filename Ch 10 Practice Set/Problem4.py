# . Add a static method in problem 2, to greet the user with hello.
import math

class Calculator:

    def __init__(self,n):
        self.num = n

    @staticmethod
    def greet(name):
        print(f"\n\tGreetings {name} ! \n")

    def sqre_root(self):
        sqr_root = math.sqrt(self.num)
        print(f"The Square Root of the {self.num} is {sqr_root}.")

    def sqr(self):
        square = self.num *self.num
        print(f"The Square of the {self.num} is {square}.")
    
    def cube(self):
        cube = self.num * self.num *self.num
        print(f"The Cube of the {self.num} is {cube}.")

name = input("Enter Your User_Name :  ")
Calculator.greet(name)

num = int(input("Enter a Number :  "))
calculate = Calculator(num)
calculate.sqre_root()
calculate.sqr()
calculate.cube()