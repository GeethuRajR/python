import calculator

a=int(input("enter the number:"))
b=int(input("enter the number:"))
ope=input("enter the operator(+,-,*,/):")

if ope=="+":
    print(calculator.add(a,b))
elif ope=="-":
    print(calculator.sub(a,b))
elif ope=="*":
    print(calculator.mul(a,b))
elif ope=="/":
    print(calculator.div(a,b))
else:
    print("invalid operator")