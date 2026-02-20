class Employee:
    pass
    # def __init__(self,salary):
    #     self.salary=salary
    # def calculate_salary(self):
    #     print(f"salary is {self.salary}")

class Manager(Employee):
    def __init__(self,base,bonus):
        # super().__init__(salary)
        self.base=base
        self.bonus=bonus

    def calculate_salary(self):
        salary_m=self.base+self.bonus
        print(f"salary is {self.base},{self.bonus}={salary_m}")

class Developer(Employee):
    def __init__(self,base,project_allowance):
        # super().__init__(salary)
        self.base=base
        self.project_allowance=project_allowance
    def calculate_salary(self):
        salary_d=self.base+self.project_allowance
        print(f"salary is {self.base},{self.project_allowance}={salary_d}")

class Intern(Employee):
    def __init__(self,fixed_stipend):
        # super().__init__(salary)
        self.fixed_stipend=fixed_stipend
    def calculate_salary(self):
        print(f"salary is {self.fixed_stipend}")

def print_calculate_salary(salaries):
    salaries.calculate_salary()

manager=Manager(25000,30000)
developer=Developer(20000,15000)
intern=Intern(18000)

print_calculate_salary(manager)
print_calculate_salary(developer)
print_calculate_salary(intern)