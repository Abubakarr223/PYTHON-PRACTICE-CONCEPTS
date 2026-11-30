class Complex:
    def __init__(self, r, i): 
        self.r = r
        self.i = i

    def __add__(self, c2):
        return Complex(self.r + c2.r, self.i + c2.i)

    def __mul__(self, c2):
        real_part = self.r * c2.r - self.i * c2.i
        imag_part = self.r * c2.i + self.i * c2.r
        return Complex(real_part, imag_part)

    def __str__(self):
        return f"{self.r}+{self.i}i"

c1r = int(input("Enter value for first real number: "))
c1i = int(input("Enter value for first imaginary number: "))
c2r = int(input("Enter value for second real number: "))
c2i = int(input("Enter value for second imaginary number: "))

c1 = Complex(c1r, c1i)
c2 = Complex(c2r, c2i)

print(c1 + c2)
print(c1 * c2)