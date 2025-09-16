import random

print("Welcome to the Number Guessing Game!")
print()
correctAnswer = random.randint(1,10)

counter = 0

while True:
    userGuess = int(input("What is your guess? Choose a number between 1 and 10: "))
    if userGuess == correctAnswer:
      counter += 1
      print()
      print(f"You got it! the correct answer was {correctAnswer}")
      print()
      print("Game Over! You guessed the correct number in", counter, "attemps.")
      break
    elif userGuess < correctAnswer:
      counter += 1
      print()
      print("Your guess was too low!")
      print()
    elif userGuess > correctAnswer:
      counter += 1
      print()
      print("Your guess was too high!")
      print()
    else:
      print()
      print("Invalid input!")
      print()