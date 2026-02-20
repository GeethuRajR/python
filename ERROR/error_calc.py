num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
ope=input("enter the operator(+,/,*,-):" )
if ope=="+":
    result=num1+num2
    print(result)
elif ope=="-":
    result=num1-num2
    print(result)
elif ope=="*":
    result=num1*num2
    print(result)
elif ope=="/":
 try:
     result=num1/num2
     print(result)
 except ZeroDivisionError:
     print("this cannot be divided by zero")
else:
    print("invalid operator")