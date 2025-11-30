class Vector_2D:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def display(self):
        print(f"2D Vextor are :  x = {self.x} & y = {self.y}")

class Vector_3D(Vector_2D):
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z = z

    def display(self):
        print(f"Vector 3D are : x = {self.x} , y = {self.y} & z = {self.z}")

vect = Vector_3D(4,5,6)
vect.display()