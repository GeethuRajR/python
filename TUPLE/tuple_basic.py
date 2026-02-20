actor=("surya","vishal","vikram","karthik","arun","vijay")
print(actor)
print(len(actor))
print(type(actor))
print(actor[-1])
print(actor[0])
print(actor[2:5])
print(actor[2:])
print(actor[:5])

# checking thr item in tuple
if "surya" in actor:
    print("yes")
else:
    print("no")

if "siva" in actor:
    print("yes")
else:
    print("no")

# loop tuple
actor=("surya","vishal","vikram","karthik","arun","vijay")
for i in actor:
    print(i)
