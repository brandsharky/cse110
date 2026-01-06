# I added some additions to this project. For starters, I added a multiline comment with my name, the date of completion, and a one sentence summary of what this program does.
# Moving on to the bulk of the program, I added an "if" statement at the beginning of the program to ask for the user's currency, and if it wasn't "US dollars", "dollars", "$",
# or any of those in .lower(), then it tells the user that the program only accepts dollars. If the user does use dollars, then it continues with the requested program. I
# added general whitespace, "\n", dollar signs, and decimal places for all the things that were printed. Finally, I added a "while" loop at the end of the program to make sure
# that the customer pays the entire amount, and if they over pay, the loop stops and displays the change owed.
"""
Brandon Arroyo
09/11/2025

Computes the price of a meal as follows by asking for the price of child and adult meals, the number of each, and then the sales tax rate.
Determines the total price of the meal. Asks for the payment amount and computes the amount of change to give back to the customer.
"""



currency = str(input("\nWhat currency will you be using? ")).lower()
if currency != "dollars" and currency != "$" and currency != "us dollars":
  print("Sorry. We only accpet US dollars.")
else:
  print()

  child_price = float(input("What is the price of a child's meal? $"))
  adult_price = float(input("What is the price of an adult's meal? $"))
  num_children = int(input("How many children are there? "))
  num_adults = int(input("How many adults are there? "))


  subtotal = (child_price * num_children) + (adult_price * num_adults)
  print(f"\nSubtotal: ${subtotal:.2f}\n")


  sales_tax_rate = float(input("What is the sales tax? ")) / 100
  tax = sales_tax_rate * subtotal
  print(f"Sales Tax: ${tax:.2f}")


  total = tax + subtotal
  print(f"Total: ${total:.2f}\n")


  payment = float(input("What is the payment amount? $"))
  while total > payment:
    print(f"That's not enough. You still owe ${(total - payment):.2f}.")
    more = float(input(f"Please enter another payment amount: $"))
    payment += more


  change = payment - total
  print(f"Change: ${change:.2f}")


