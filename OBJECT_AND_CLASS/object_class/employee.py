class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary
    def i(self):
        print("id is",self.id)
    def n(self):
        print("my name is",self.name)
    def s(self):
        print("salary is",self.salary)
employee1=Employee(101,"amina",35000)
employee2=Employee(102,"anju",40000)
employee3=Employee(103,"geethu",50000)
print(employee1.id,employee1.name,employee1.salary)
print(employee2.id,employee2.name,employee2.salary)
print(employee3.id,employee3.name,employee3.salary)
employee1.n()
employee1.s()
employee2.n()
employee2.s()
employee3.n()
employee3.s()