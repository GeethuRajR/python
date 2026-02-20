num=int(input("enter the number:"))
sum=0
temp=num
while num>0:
        digit=num%10
        sum+=digit**3
        num=num//10
if temp==sum:
    print("Amstrong Number")
else:
    print("Not a Amstrong Number")









