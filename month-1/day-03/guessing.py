import random

secret = random.randint(1,100)
attempts = 0
print("I am thinking of a number between 1 to 100")

while True:
    guess=  int(input("Make a guess: "))
    attempts += 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"You got it! The answer was {secret}.")
        print(f"You guessed it in {attempts} attempts.")
        break
    