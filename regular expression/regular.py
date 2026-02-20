import re
txt="My name is Geethu"
x=re.search("^My.*Geethu$",txt)

if x:
    print("yes")
else:
    print("no")