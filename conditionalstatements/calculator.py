num1=int(input('enter the first number:'))
num2=int(input('enter the second number:'))
ope=input('enter the operator:')
if ope=='+':
   result=num1+num2
elif ope=='-':
     result=num1-num2
elif ope=='*':
     result=num1*num2
elif ope=='/':
     result=num1/num2
elif ope=='%':
    result=num1%num2
elif ope=='//':
    result=num1//num2
elif ope=='**':
    result=num1**num2
else:
    result='invalid operator'
print(result)