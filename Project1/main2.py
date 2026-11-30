import random

moves = {"r": "Rock", "p": "Paper", "s": "Scissors"}
winning = {"r": "s", "p": "r", "s": "p"}

computer_choice = random.choice(list(moves.keys()))
youstr = input("Enter r, p, or s: ").lower()

if youstr not in moves:
    print("Invalid input! Please enter r, p, or s.")
else:
    print(f"You chose {moves[youstr]}\nComputer chose {moves[computer_choice]}")

    if computer_choice == youstr:
        print("It's a draw!")
    elif winning[youstr] == computer_choice:
        print("You win!")
    else:
        print("You lose!")
