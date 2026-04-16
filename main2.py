#polymorphism on a program to calculate the area of different shapes
class Triangle:
    def __init__(self,base,height):
        self.base = base
        self.height = height
    #method-used to display the area
    def area(self):
        print("Area",0.5*self.base*self.height)
class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def area(self):
        print("Area=",self.length*self.width)
base = int(input("Enter the base of triangle:"))
height = int(input("Enter the height of triangle:"))
length = int(input("Enter the length of rectangle:"))
width = int(input("Enter the width of rectangle:"))
tri = Triangle(base,height)
rect = Rectangle(length,width)
for shape in(tri,rect):
    shape.area()