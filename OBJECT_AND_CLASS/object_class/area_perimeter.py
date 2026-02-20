class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        print("area is",self.length*self.breadth)
    def perimeter(self):
        print("perimeter is",2*(self.length+self.breadth))
rectangle1=Rectangle(3,5)
rectangle2=Rectangle(5,8)
print(rectangle1.length,rectangle1.breadth)
# print(rectangle2.length,rectangle2.breadth)
rectangle1.area()
rectangle1.perimeter()
# rectangle2.area()
# rectangle2.perimeter()