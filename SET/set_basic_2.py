birds={"parrot","crow","pigeon","kingfisher","ostrich"}
print(birds)

for i in birds:
    print(i)

# checking an item in the set
print("peacock" in birds)

# updating a new set to a set
fruits={"mango","orange"}
birds.update(fruits)
print(birds)

# adding or updating a list to a set
set={"one","two","three"}
list=["kiwi","orange"]
set.update(list)
print(set)