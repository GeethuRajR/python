num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
class Calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def addition(self):
        print(num1+num2)
    def subtraction(self):
        print(num1-num2)
    def multipliation(self):
        print(num1*num2)
    def division(self):
        print(num1/num2)
operation=Calculator(num1,num2)
print(operation.num1,operation.num2)
operation.addition()
operation.subtraction()
operation.multipliation()
operation.division()