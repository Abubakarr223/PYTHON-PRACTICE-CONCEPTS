#  __Forms__

from random import randint, choice


class __form__:
    def __init__(self, numb, divi):

        self.numb = numb
        self.divi = divi

    def say(self):
        print(f"Your form num is: {self.numb}\nYour form division is: {self.divi}")


class __context__(__form__):

    def __init__(self, name, age, gender, serialNo):
        self.name = name
        self.gender = gender
        self.age = age
        self.serialNo = serialNo

    def say(self):
        print(
            f"Your name: {self.name}\nYour age: {self.age}\nYour gender: {self.gender}\nYour serial number: {self.serialNo}"
        )


numb = randint(1, 100000)
divi = choice(["A", "B", "C", "D"])
name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")
serialNo = randint(10000000, 100000000)
form = __form__(numb, divi)
form.say()

context = __context__(name, age, gender, serialNo)
context.say()
