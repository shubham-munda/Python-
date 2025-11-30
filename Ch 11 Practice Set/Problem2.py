# 2. Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from
# ‘Pets’. Add a method ‘bark’ to class ‘Dog’.

class Animal:
    def __init__(self,name):
        self.naam = name

    def display(self):
        print(f"This is an animal named {self.naam}")

class Pets(Animal):
    def __init__(self,naam):
        super().__init__(naam)

    def view(self):
        print(f"{self.naam} is a Pet Animal")

class Dog(Animal):
    def __init__(self,naam):
        super().__init__(naam)

    def bark(self):
        print(f"{self.naam} does Woof ! Woof !")

ani = Dog("Kayden")
ani.bark()
