"""
Brandon Arroyo
09/16/2025
"""



percentage = int(input("What percent did you get for this class? "))

if percentage >= 90:
  grade = "A"
elif percentage >= 80:
  grade = "B"
elif percentage >= 70:
  grade = "C"
elif percentage >= 60:
  grade = "D"
else:
  grade = "F"


last_digit = percentage % 10

if last_digit >= 7:
  grade += "+"
elif last_digit < 3:
  grade += "-"


print(f"You recieved an {grade}")

if percentage >= 70:
  print("Well done! You passed the class")
else:
  print("You failed your class")
