import random
m = {"r": "Rock", "p": "Paper", "s": "Scissors"}
w = {"r": "s", "p": "r", "s": "p"}
c, y = random.choice("rps"), input("Enter r, p, or s: ").lower()
if y in m:
    print(f"You: {m[y]}\nPC: {m[c]}")

    if(w[y] == c):
        print("You Win!")
    elif(y == c):
        print("Draw!")
    else:
        print("You Lose!")

else:
    print("Invalid input! Please enter r, p or s")