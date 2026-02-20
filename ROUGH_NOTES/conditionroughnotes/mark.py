mark=float(input('enter the mark:'))
if mark>=90:
    print('GRADE A')
elif mark<90 and mark>=80:
    print('GRADE B')
elif mark<80 and mark>60:
    print('GRADE C')
elif mark<=60:
    print('GRADE D')