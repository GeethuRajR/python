x=int(input("enter the number:"))
y=int(input("enter the number:"))
largest=lambda x,y:x if x>y else y
result=largest(x,y)
print(result)


