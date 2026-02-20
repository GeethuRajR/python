num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
operator=input("enter the operator(+,-,*,/):")
class Calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def addition(self):
        print(f"{self.num1}+{self.num2}=",self.num1+self.num2)
    def subtraction(self):
        print(f"{self.num1}-{self.num2}=",self.num1-self.num2)
    def multiplication(self):
        print(f"{self.num1}*{self.num2}=",self.num1*self.num2)
    def division(self):
        print(f"{self.num1}/{self.num2}=",self.num1/self.num2)
result=Calculator(num1,num2)
if operator=="+":
    result.addition()
elif operator=="-":
    result.subtraction()
elif operator=="*":
    result.multiplication()
elif operator=="/":
    result.division()
else:
    print("Invalid operator")