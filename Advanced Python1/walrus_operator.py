# Using walrus operator 
if (n := len(input("Enter a word: "))) > 3: 
    print(f"List is too long ({n} elements, expected <= 3)") 
elif n == 0:
    print("List is empty")
else:
    print("Everything is good")
# Output: List is too long (5 elements, expected <= 3) 
