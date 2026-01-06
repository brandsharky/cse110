# I added some additions to this project. For starters, I added a multiline comment with my name, the date of completion, and a one sentence summary of what this program does.
# Moving on to the bulk of the program, I lengthened the program to include a 2nd adjective, the name of the celebrity, a 4th verb, and a resturant. Both the celebrity and
# and resturan variables have the .title() method acting on them to improve user input for the story. Finally, instead of simply printing the story, I assigend it to a variable
# with a multiline f-string and then printed the variable seperately

"""
Author: Brandon Arroyo
Date: 9/04/2025

This program creates a mad lib story using user input.
"""



print("\nEnter the following\n")
adjective1 = input("Adjective: ")
animal = input("Animal: ")
verb1 = input("Verb(-ing): ")
exclamation = input("Exclamation: ").capitalize()
verb2 = input("Another Verb: ")
verb3 = input("Yes, Another Verb: ")

adjective2 = input("Another Adjective: ")
celebrity = input("Celebrity: ").title()
verb4 = input("Last Verb(-ed): ")
resturant = input("Resturant: ").title()


message = f"""
The other day, I was really in trouble. It all started when I saw a very
{adjective1} {animal} {verb1} down the hallway. "{exclamation}!" I yelled. But all
I could think to do was to {verb2} over and over. Miraculously,
that caused it to stop, but not before it tried to {verb3}
right in front of my family. You have no idea how {adjective2} {celebrity}
was. All of a sudden, the {animal} {verb4} all over the {resturant}.
"""

print("\nYour story:")
print(message)


