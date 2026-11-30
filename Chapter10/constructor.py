class Employee: # This is an object

    language = "Python"  #This is an attribute
    salary = 1000000  #This is an attribute

    def __init__(self, name, language, salary): # It is a "DUNDER" method
        self.language = language
        self.name = name
        self.salary = salary
        print(f"I am creating an object")

    @staticmethod
    def greet():
        print("Excellent")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

abu = Employee("Abubakar: ", "Python", 100000)
print(abu.name, abu.language, abu.salary)
# abu.name = "Abubakar"

# The syntaxes or methods starting with __  __ are called "dunders"
# Dunders are use to call a function carrying an object's attributes without giving an argument while an object is called