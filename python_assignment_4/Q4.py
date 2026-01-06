# Q4. Create a class Shape with a method area().
# Create subclasses Circle,Rectangle, and Tringle that override the area()
# method

class Shape: #parent class
    def area(self):
        return "area is not defined"

class Circle(Shape):  #child class
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius #circle formmula

class Rectangle(Shape):  #child class
    def __init__(self,length,width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width #rectangle formula
    
class Triangle(Shape):  #child class
    def __init__(self,base,height):
        self.base = base
        self.height = height
    
    def area(self):
        return 1/2 * self.base * self.height #Triangle formula

S1 = Circle(3)  #child class
print("Area of Circle is",S1.area())

S1 = Rectangle(15,5)
print("Area of Rectangle is",S1.area())

S1 = Triangle(10,15)
print("Area of a Triangle is",S1.area())