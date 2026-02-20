totaldays=int(input('enter the total day:'))
absentday=int(input('enter the absent day:'))
presentday=totaldays-absentday
if presentday>0:
     result=(presentday/totaldays)*100
     print(f'percentage of attendence is {result}')
else:
    print("zero")

