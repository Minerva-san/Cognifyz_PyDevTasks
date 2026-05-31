import random
def getparameters():
    min_num = int(input("Enter minimum: "))
    max_num = int(input("Enter maximum: "))
    number = random.randint(min_num, max_num)
    return min_num, max_num, number
min_num, max_num, number = getparameters()
while True:
    guess = int(input(f"Guess a number between {min_num} and {max_num}: "))
    if guess == number:
        print("Congratulations! You guessed the number.")
        again = input("Do you want to guess again? (y/n): ")
        if again.lower() == "y":
            min_num, max_num, number = getparameters()
        else:
            break
    elif guess < number:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")