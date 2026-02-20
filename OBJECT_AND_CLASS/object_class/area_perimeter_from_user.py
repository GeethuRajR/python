length=int(input("enter the length:"))
breadth=int(input("enter the breadth:"))
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        print("area is",self.length*self.breadth)
    def perimeter(self):
        print("perimeter is",2*(self.length+self.breadth))
rectangle=Rectangle(length,breadth)
print(rectangle.length,rectangle.breadth)
rectangle.area()
rectangle.perimeter()