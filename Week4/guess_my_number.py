# Brandon Arroyo
# 09/24/2025

import random



print("\n\tGuess My Number By Brandon Arroyo")

keep_playing = "yes"
while keep_playing == "yes":

  print("\nI am thinking of a number between 1 and 100. Try to guess it in as few guesses as you can.")

  magic_number = random.randint(0, 100)
  guess_count = 0
  guess = -1

  while guess != magic_number:

    guess = int(input("What is your guess? "))
    guess_count += 1

    if guess < magic_number:
      print("Higher...")
    elif guess > magic_number:
      print("Lower...")
    else:
      print("You guessed it!")

  print(f"It took you {guess_count} guesses")
  keep_playing = str(input("Would you like to play again(yes/no)? ")).lower()

print("\nThanks for playing.")


