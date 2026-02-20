ai1=["geethu","ameen","anju","akash","amina","abhinav","abhay"]
print(ai1[0])
print(ai1[-1])
print(ai1[3:6])

if "geethu" in ai1:
    print("yes")
else:
    print("no")

if "athira" in ai1:
    print("yes")
else:
    print("no")

# value changing
ai1[3]="hari"
print(ai1)

# insert a new value
ai1.insert(1,"Gouthu")
print(ai1)

ai1.append("Akshay")
print(ai1)

ai2=["jasmine","rose","thulasi"]
ai1.extend(ai2)
print(ai1)

ai1.remove("abhinav")
print(ai1)

ai1.pop(3)
print(ai1)

ai1.pop()
print(ai1)

del ai1[2]
print(ai1)

ai1.clear()
print(ai1)

del ai1