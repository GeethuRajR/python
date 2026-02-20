# 9. Create a list of 5 numbers and print the largest number.

n=int(input("enter the list:"))
list1=[]
for i in range(n):
    x=int(input("enter the number:"))
    list1.append(i)
# print(list1)

largest=x
for i in list1:
    if i>=n:
        print(largest)

