# num=int(input('enter the number:'))
# if num%3==0 and num%5==0:
#     print('it is divisible by 3 and 5')
# else:
#     print('it is not divisible by 3 and 5')
#


num=int(input('enter the number:'))
if num%3==0 and num%5==0:
    print('it is divisible by 3 and 5')
elif num%3==0 and num%5!=0:
    print('it is only divisible by 3')
elif num%3!=0 and num%5==0:
    print("it is only divisible by 5")
else:
    print("it is not divisible by 3 and 5")