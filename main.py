secret_number = 7
guess_count = 0
guess_limit = 5

print("Welcome to the Number Guessing Game!")
print("You have 5 chances to guess the secret number.")

while guess_count < guess_limit:
    try:
        guess = int(input("Guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    guess_count += 1

    if guess == secret_number:
        print("You won!")
        break
else:
    print("Sorry, you lose.")
