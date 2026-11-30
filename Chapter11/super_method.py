class Tempreture:
    a = input("Enter a number: ")

    def __init__(self):
        print(f"This is the constructor of Tempreture class: {self.a}")


class Pressure(Tempreture):
    b = input("Enter a number: ")

    def __init__(self):
        super().__init__()
        print(f"This is the constructor of Pressure class: {self.b}")


class Density(Pressure):
    c = input("Enter a number: ")

    def __init__(self):
        super().__init__()
        print(f"This is the constructor of Density class: {self.c}")


o = Tempreture()
o = Pressure()
o = Density()

# print(o.a)
# print(o.a, o.b)
# print(o.a, o.b, o.c)
