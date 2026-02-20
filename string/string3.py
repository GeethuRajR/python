# string format
# age=22
# txt="My name is Geethu,I am"+age
# print(txt)
# it cause an error
from xml.dom.pulldom import CHARACTERS

# so we use f-strings OR format()
age=22
txt=f"My name is Geethu,I am {age}"
print(txt)

# format

# escape character
# txt="We are the so-called "vikings" from the north."
# print(txt)
# this shows error while in printing
# so we use
# to show that word in double inverted comas
txt="We are the so-called \"vikings\" from the north."
print(txt)


         # CHARACTERS
print("This is a backslash:\\")

print('It\'s Python!')

print("He said,\"Hello\"")

print("Line1\nLine2")

print("Name\tAge")

print("Hello\rWorld")

print("Helloo\b")

print("Hello\fWorld")

print("\a")

print("Hello\vWorld")

print("\101")
print("\102")
print("\105")
print("\200")
print("\141")

print("\x41")

# by aminas brain
print("\41")
