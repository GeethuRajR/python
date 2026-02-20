name=str(input("enter the name:"))
mark=int(input("enter the mark"))

class Students:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark
    def display(self):
        print(self.name ,self.mark)
student1=Students(name,mark)
student1.display()
