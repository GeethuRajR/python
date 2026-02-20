base=int(input("enter the base:"))
height=int(input("enter the height:"))

class Shapes:
    pass
class Triangle(Shapes):
    def __init__(self,base,height):
        self.base=base
        self.height=height
    def area_triangle(self):
        return 0.5 * self.base * self.height

side=int(input("enter the side:"))

class Square(Shapes):
    def __init__(self,side):
        self.side=side
    def area_square(self):
        return self.side * self.side

triangle=Triangle(base,height)
print(f"Area of triangle is {triangle.area_triangle()}")
square=Square(side)
print(f"Area of square is {square.area_square()}")