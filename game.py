import random

number = random.randint(1, 10)
attempts = 0
max_attempts = 5

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 10")
print("You have 5 attempts")

while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == number:
        print("🎉 Congratulations! You guessed the correct number.")
        break
    elif guess < number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")

if guess != number:
    print("❌ Sorry! The correct number was:", number)

