# Basic Inheritance Example

class Millionaire:
    def millionaire(self):
        print("I am Millionaire.")

class Billionaire(Millionaire):
    def billionaire(self):
        print("I am Billionaire But my Parent is Millionaire.")

money = Billionaire()
money.millionaire()
money.billionaire()


#Types Of Inheritance Example
#Single Inheritance
class Parent:
    def fun1(self):
        print("Parent")

class Child(Parent):
    def fun2(self):
        print("Child")

obj = Child()
obj.fun1() #Parent Method
obj.fun2() #Parent Method

#MultiLevel Inheritance
class GrandParent:
    def fun1(self):
        print("I am GrandParent")

class Parent(GrandParent):
    def fun2(self):
        print("I am  Parent")

class Child(Parent):
    def fun3(self):
        print("I am Child")

obj = Child()
obj.fun1()
obj.fun2()
obj.fun3()

#Multiple Inheritance

class Father:
    def fun1(self):
        print("I Father")

class Mother: 
    def fun2(self):
        print("I Mother")

class Sister:
    def fun3(self):
        print("I Sister")

class Child(Father,Mother,Sister):
    def fun4(self):
        print("I Smallest")

obj = Child()
obj.fun1()
obj.fun2()
obj.fun3()
obj.fun4()