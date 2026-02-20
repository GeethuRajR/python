totaldays=float(input('enter the total day:'))
absentday=float(input('enter the absent day:'))
presentday=totaldays-absentday
percentage=((presentday/totaldays)*100)
    print(f'percentage is{percentage}')
