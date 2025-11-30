# Write a class “Calculator” capable of finding square, cube and square root of a
# number.

import math

class Calculator:
    def __init__(self,num):
        self.num = num

    def square(self):
        square = self.num*self.num
        print(f"The square of {self.num} is : {square}")

    def cube(self):
        cube = self.num*self.num*self.num
        print(f"The cube of {self.num} is : {cube}")

    def square_root(self):
        square_root = math.sqrt(self.num)
        print(f"The square of {self.num} is : {square_root}")

solution = Calculator(4)

solution.square()
solution.cube()
solution.square_root()