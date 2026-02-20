class Shapes:
    pass

class Rectangle(Shapes):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area_rectangle(self):
        return self.length * self.breadth

class Circle(Shapes):
    def __init__(self,radius):
        self.radius=radius
    def area_circle(self):
        return 3.14 * self.radius * self.radius

rectangle1=Rectangle(3,4)
print(f"Area of rectangle is {rectangle1.area_rectangle()}")
circle1=Circle(5)
print(f"Area of circle is {circle1.area_circle()}")

