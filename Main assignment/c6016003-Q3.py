import random

number = random.randint(1, 100)

for i in range(5):
    guess = int(input("Guess a number between 1 and 100: "))

    if guess == number:
        print("Win!")
        break

    elif guess > number:
        print("Go lower")

    else:
        print("Go higher")

else:
    print("You failed, the number was", number)
