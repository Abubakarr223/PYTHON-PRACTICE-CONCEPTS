class Tempreture:
    a = 30

class Pressure(Tempreture):
    b = 40

class Density(Pressure):
    c = 50

o = Tempreture()
o = Pressure()
o = Density()
print(o.a)
print(o.a, o.b)
print(o.a, o.b, o.c)