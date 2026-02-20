department={"name":"Geethu",
            "course":"ai",
            "year":2024}
print(department)
if "anju" in department:
    print("yes")
else:
    print("no")

department["name"]="Goutham"
print(department)

department.update({"mark":93})
print(department)

department.pop("course")
print(department)

department.popitem()
print(department)

del department["name"]
print(department)

department.clear()
print(department)

del department
print(department)