class Employee:
    company = "ITC"

    # self.name = name
    # self.salary = salary
    def show(self):
        print(f"The name of the employee {self.name} and salary is {self.salary}")


# class Programmer:
#     company = "ITC Infotech"
#     def show(self):
#             print(f"The name of the employee {self.name} and salary is {self.salary}")

#     def showlanguage(self):
#         print()

# class Profession:
#     company = "Infotech"
#     def __init__(self, profession):
#         self.profession = profession
#     def show(self):
#         print(f"The profession is {self.profession}")


class Programmer(Employee):
    company = "ITC Infotech"

    def show(self):
        print(f"The name of the employee {self.name} and salary is {self.salary}")


a = Employee()
# b = Profession()
c = Programmer()

print(a.company, c.company)

# (((((())))))
