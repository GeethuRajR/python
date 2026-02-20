# logical error

# def add(a,b):
#     return a-b
# print(add(2,3))

# value error

# try:
#     a = int(input("enter the number:"))
#     print(a)
# except ValueError:
#      print("this is value error")
# else:
#      print(a)
# finally:
#      print("done")


# type error
try:
   a=int(input("enter the list items:"))
   list1=[]
   for i in range(a):
       x=(input("enter the items:"))
       list1.append(x)
   print(list1)
except TypeError:
    print("this is type error")
else:
    print(type(list1))
finally:
    print("done")




# def set_age(age):
#     if age<0:
#         raise ValueError("Age cannot be negative")
#     print("Age set to",age)
# set_age(-5)