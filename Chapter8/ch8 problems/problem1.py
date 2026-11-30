
a = int(input("Number1: "))
b = int(input("Number2: "))
c = int(input("Number3: "))

def greatest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c

print(greatest(a, b, c))