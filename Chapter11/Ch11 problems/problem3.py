class __Employee__:
    salary = 576
    increement = 25

    @property
    def salaryAfterIncree(self):
        return (self.salary + self.salary * (self.increement/100))

    @salaryAfterIncree.setter
    def salaryAfterIncree(self, salary):
        self.increement = ((salary/self.salary)-1)*100

e = __Employee__()
e.salaryAfterIncree = 720.0
print(e.increement)