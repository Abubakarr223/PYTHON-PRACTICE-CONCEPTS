from random import randint

n = randint(1, 100)
a = -1
guesses = 0
while (a != n):
    guesses += 1
    a = int(input("Guess the number: "))

    if a > n:
        guesses += 1
        print("Lower number please")
    elif a < n:
        guesses += 1
        print("Higher number please")
    else:
        print(f"You have guessed right! the number is: {n} \nIn {guesses} attempt.")
        break

