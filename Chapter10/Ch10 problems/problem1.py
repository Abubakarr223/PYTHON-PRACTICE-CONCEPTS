class programmer:
    Company = "Microsoft"

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

a = programmer("Abubakar", 2500000, 411001)
information = input("Enter the secret code: ")

if (information == "@ABUabu213"):
    print("Name: "a.name, "Salary: "a.salary, "Pin: "a.pin, "Company: "a.Company)
else:
    print("Wrong code!")
