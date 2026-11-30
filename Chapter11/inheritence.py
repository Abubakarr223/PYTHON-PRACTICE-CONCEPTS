class Employee:
    company = "ITC"

    def show(self):
        print(f"The name of the employee {self.name} and salary is {self.salary}")

# class Programmer:
#     company = "ITC Infotech"
#     def show(self):
#             print(f"The name of the employee {self.name} and salary is {self.salary}")

#     def showlanguage(self):
#         print()
class Programmer(Employee):
    company = "ITC Infotech"
    def show(self):
        print(f"The name of the employee {self.name} and salary is {self.salary}")
a = Employee()
b = Programmer()

print(a.company, b.company)
