try:
    a = int(input("Enter a number: "))
    print(a)
except ZeroDivisionError as z: 
    print("Heyyy")
    print(z)
# Code 
except TypeError as t:
    print("Heyyy")
    print(t)
# Code 
except ValueError as v:
    print("Heyyy")
    print(v)
# Code 
except Exception as e:
    print(e)

print("Thank You")