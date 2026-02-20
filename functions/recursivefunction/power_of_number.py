n1=int(input("enter the number:"))
n2=int(input("enter the number:"))
def square(n1,n2):
    if n2==0:
        return 1
    else:
        return n1*square(n1,n2-1)
result=square(n1,n2)
print(result)