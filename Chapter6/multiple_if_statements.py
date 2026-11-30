a = int(input("Enter your age: "))
# If statement 1
if(a%2 ==0):
    print("Your age is even")

# If, elif, else ladder 
# If statement 2
if(a>=18):
    print("You are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are entering an invalid number")

elif(a==0):
    print("You are entering zero which is not valid")

else:
    print("Yoy are below the age of consent")

print("Finito")