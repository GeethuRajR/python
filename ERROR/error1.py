# try except method

try:
    a=10/0
except ZeroDivisionError:
    print("this cannot divided by zero")
else:
    print(a)
finally:
    print("Division successful")


