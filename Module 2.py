
import random

number = random.randint(1, 100)
attempts = 0

print("================================")
print("       NUMBER GUESSING GAME")
print("================================")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess < number:
        print("Too low! Try a higher number.")
    elif guess > number:
        print("Too high! Try a lower number.")
    else:
        print("\nCongratulations! You guessed correctly!")
        print("The number was:", number)
        print("Total attempts:", attempts)
        break

print("\nThank you for playing!")
