a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

if a or b == 0:
    raise ZeroDivisionError("We can't divide by 0")

print(f"The division is : {a/b}")