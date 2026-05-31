import random

number = random.randint(1, 100)
while True:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess == number:
        print("Congratulations! You guessed the number.")
        again = input("Do you want to guess again? (y/n): ")
        if again.lower() == "y":
            number = random.randint(1, 100)
        else:
            break
    elif guess < number:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")