import calculator

a=int(input("enter the number:"))
b=int(input("enter the number:"))

choice=input("enter the choice(1=add,2=sub,3=mul,4=div):")

if choice=="1":
    print(calculator.add(a,b))
elif choice=="2":
    print(calculator.sub(a,b))
elif choice=="3":
    print(calculator.mul(a,b))
elif choice=="4":
    print(calculator.div(a,b))
else:
    print("invalid choice")