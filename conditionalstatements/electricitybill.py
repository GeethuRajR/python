unit=float(input('enter the unit:'))
if unit<=100:
    print('no charge')
elif unit<=200:
    charge=(unit-100)*5
    print('charge', charge)
elif unit>200:
    charge=500+(unit-200)*10
    print('charge:',charge)