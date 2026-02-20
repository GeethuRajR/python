odd=[1,3,5,7,9]
even=[2,4,6,8]
print(odd[1])
print(even[2])

if 3 in odd:
    print("yes")
else:
    print("no")

odd.extend(even)
print(odd)

odd.insert(5,0)
print(odd)

odd.append(10)
print(odd)

odd.remove(0)
print(odd)

odd[3]=33
print(odd)
