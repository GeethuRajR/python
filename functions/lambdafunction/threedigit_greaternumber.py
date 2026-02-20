a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
greatest=lambda a,b,c:a if a>b and a>c else b if b>a and b>c else c
result=greatest(a,b,c)
print(result)