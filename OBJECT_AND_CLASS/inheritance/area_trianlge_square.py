class Shapes:
    pass
class Triangle(Shapes):
    def __init__(self,base,height):
        self.base=base
        self.height=height
    def area_triangle(self):
        return 0.5 * self.base * self.height

class Square(Shapes):
    def __init__(self,side):
        self.side=side
    def area_square(self):
        return self.side * self.side

triangle1=Triangle(3,5)
print(f"Area of triangle is {triangle1.area_triangle()}")
square1=Square(6)
print(f"Area of square is {square1.area_square()}")