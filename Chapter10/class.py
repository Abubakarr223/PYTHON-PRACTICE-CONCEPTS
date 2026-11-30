class Employee: # This is an object

    language = "Py"  #This is an attribute
    salary = 1000000  #This is an attribute

abu = Employee()
abu.name = "Abubakar: " #This is an instance attribute
print(abu.name, abu.language, abu.salary)

# Instance attributes are those attributes which can be added instantly by adding .attribute. Such as "abu.name".
