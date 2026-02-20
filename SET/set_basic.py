birds={"parrot","crow","pigeon","kingfisher","ostrich"}
print(type(birds))
print(len(birds))
print(birds)

birds.add("hummingbird")
print(birds)

birds.remove("crow")
print(birds)

x=birds.pop()
print(x)

birds.discard("peacock")
print(birds)