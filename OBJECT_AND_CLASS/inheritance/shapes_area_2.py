length=int(input("Enter the length:"))
breadth=int(input("Enter the breadth:"))
radius=int(input("Enter the radius:"))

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

rectangle=Rectangle(length,breadth)
print(f"Area of rectangle is {rectangle.area_rectangle()}")
circle=Circle(radius)
print(f"Area of circle is {circle.area_circle()}")

