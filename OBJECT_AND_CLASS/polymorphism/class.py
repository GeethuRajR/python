class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        print(f"{self.name},{self.age}")

class Student(Person):
    def __init__(self,name,age,student_id):
        super().__init__(name,age)
        self.student_id=student_id
    def introduce(self):
        # super().introduce()
        print(f"{self.name},{self.age} and id is {self.student_id}")

class Teacher(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary
    def introduce(self):
        # super().introduce()
        print(f"{self.name},{self.age} and salary is {self.salary}")

def print_introduce(introduces):
    introduces.introduce()

person=Person("geethu",20)
student=Student("amina",20,1)
teacher=Teacher("anju",25,24000)

print_introduce(person)
print_introduce(student)
print_introduce(teacher)

