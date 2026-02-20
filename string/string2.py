# slicing
b="Hello,World!"
print(b[2:7])

# slice from the start
b="Hello,World!"
print(b[:5])

# slice to the end
b="Hello,World!"
print(b[2:])

# negative indexing
b="Hello,World!"
print(b[-5:-2])
# print(b[-5:2])=both values should be -ve


         # MODIFY STRING
# Upper case
a="Hello,World!"
print(a.upper())

# lower case
a="Hello,World!"
print(a.lower())

# remove whitespace
a= " Hello,World! "
print(a.strip())

# replace string
a="Hello,World!"
print(a.replace("H","J"))

# a="Hello,World!"
# b="geethu"
# print(a.replaceb)

# split string
a="Hello,World!"
print(a.split(","))

# string concatenation
# using +
a="Hello"
b="World"
c=a+b
print(c)

# using " "
a="Hello"
b="World"
c=a+" "+b
print(c)
