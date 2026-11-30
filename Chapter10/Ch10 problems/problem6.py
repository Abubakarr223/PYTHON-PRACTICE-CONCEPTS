class Calculator:

    def __init__(abu, n):
        abu.n = n

    def square(abu):
        print(f"The square is {abu.n*abu.n}")

    def cube(abu):
        print(f"The cube is {abu.n*abu.n*abu.n}")

    def squareroot(abu):
        print(f"The square root is {abu.n **1/2}")

    @staticmethod
    def greet():
        print("Hello")

N = int(input("Enter a number: "))
a = Calculator(N)
a.square()
a.cube()
a.squareroot()

a.greet()