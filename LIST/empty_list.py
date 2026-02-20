numbers=int(input("enter the limit of list:"))
list1=[]
for i in range(numbers):
    i=int(input("enter the number:"))
    list1.append(i)
print(list1)

# for negative numbers
for i in list1:
    if i<0:
        print(i)

# for positive numbers
for i in list1:
    if i>0:
        print(i)





