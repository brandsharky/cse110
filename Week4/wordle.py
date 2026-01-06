# I made lots of improvements to this program. The first, I added my name and date to the top of the program. Then, I imported the random module because I made a list of words
# that the program randomly chooses from and that random choice becomes my secret word. I also added comments to the important parts of the program. In addition, I created
# an infinite While loop that is only broken when the user guesses the secret word correctly.

# Brandon Arroyo
# 09/25/2025

import random


print("\n\tWordle by Brandon Arroyo\n")
print("I'm thinking of a word. Try to guess it in as few guesses as you can.\n")


secret_words = ["Brandon", "Python", "Google", "Minecraft", "Barcelona", "Messi", "Beach"]
secret_word = random.choice(secret_words).lower()
guesses = 0

# First Blank Hint
hint = "_ " * len(secret_word)
print(f"Your hint is: {hint}\t({len(secret_word)} letters)")


while True:
  user_guess = str(input("What is your guess? ")).lower()
  guesses += 1

  # Checks if the guess is the same length as the secret_word
  if len(user_guess) != len(secret_word):
    print("Sorry, the guess must have the same number of letters as the secret word.\n")
    continue

  # Checks if user guessed word
  if user_guess == secret_word:
    break

  # New Hint
  new_hint = []
  for i in range(len(secret_word)):
    if user_guess[i] == secret_word[i]:
      # Correct letter in correct spot
      new_hint.append(user_guess[i].upper())
    elif user_guess[i] in secret_word:
      # Correct letter but wrong spot
      new_hint.append(user_guess[i].lower())
    else:
      # Not in word at all
      new_hint.append("_")

  print("Your hint is:", " ".join(new_hint))


print("\nCongratulations! You guessed it.")
print(f"It took you {guesses} guesses.")


