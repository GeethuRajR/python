a=int(input("enter the number:"))
b=int(input("enter the number:"))
smallest=lambda a,b:a if a<b else b
result=smallest(a,b)
print(result)