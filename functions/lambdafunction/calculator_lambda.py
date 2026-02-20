num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
operator=input("enter the operator(+,-,*,/):")
addition=lambda num1,num2,num3:num1+num2
result1=addition(num1,num2,num3)
subtraction=lambda num1,num2:num1-num2
result2=subtraction(num1,num2)
multiplication=lambda num1,num2:num1*num2
result3=multiplication(num1,num2)
division=lambda num1,num2:num1/num2
result4=division(num1,num2)

if operator=="+":
    print(result1)
elif operator=="-":
    print(result2)
elif operator=="*":
    print(result3)
elif operator=="/":
    print(result4)
else:
    print("Invalid operator")