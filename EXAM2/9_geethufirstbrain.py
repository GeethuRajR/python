a=int(input("enter the number 1:"))
b=int(input("enter the number 2:"))
c=int(input("enter the number 3:"))
d=int(input("enter the number 4:"))
e=int(input("enter the number 5:"))

list=[a,b,c,d,e]

print(list)

if a>b and a>c and a>d and a>e:
    print("a is largest")
elif a>b and a>c and a>d and a>e:
    print("a is largest")
elif b>a and b>c and b>d and b>e:
    print("b is largest")
elif c>a and c>b and c>d and c>e:
    print("c is largest")
elif d>a and d>b and d>c and d>e:
    print("d is largest")
elif e>a and e>b and e>c and e>d:
    print("e is largest")