class Employee: # This is an object

    language = "Python"  #This is an attribute
    salary = 1000000  #This is an attribute

    @staticmethod # Staticmethod is an another way to run a function call, but independently recognized
    def greet():
        print("Excellent")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

abu = Employee()
abu.language = "HTML" #This is an instance attribute
print(abu.language, abu.salary)
# Instance attributes are those attributes which can be added 
# instantly by adding .attribute. Such as "abu.name".
abu.getInfo()
# Employee.getInfo(abu)