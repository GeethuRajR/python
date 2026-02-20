class Cts:
    def __init__(self,name,department):
        self.name=name
        self.department=department
    def print_details(self):
        print(f"{self.name} department is {self.department}")
class Students(Cts):
    pass
class Faculties(Cts):
    def __init__(self,name,department,salary):
        super().__init__(name,department)
        self.salary=salary
    def print_faculty(self):
        print(f"{self.name} salary is {self.salary}")
student1=Students("Geethu","AI")
student1.print_details()
student2=Students("Amina","AI")
student2.print_details()
faculty1=Faculties("Anju","AI",25000)
faculty1.print_details()
faculty1.print_faculty()
faculty2=Faculties("Parvathy","AI",23000)
faculty2.print_details()
faculty2.print_faculty()