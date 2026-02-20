n=int(input("enter the limit of list:"))
li=[]
for i in range(n):
   x=int(input("enter an element:"))
   li.append(x)
   print("entered list:",li)
final_list=list(lambda y=(y%2!=0),li)
print(final_list)