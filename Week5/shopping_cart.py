"""
This program has numerous additions that I added. First of all, I imported the decimal module so that the decimals and sums of the program don't have rounding errors.
I also imported the time module so that after every action there is a small delay so that the reader can actually read the output of the program. I also made every
action in the user could choose a function so that it is more functional and cleaner. Overall, I added things to make the output cleaner for the user. As for the actions, I did the following:

add item - made use input title case; used Decimal

view cart - check if shopping_list is empty and displays a message that it is empty

remove item - check if shopping_list is empty and displays a message that it is empty; prints shopping_list items; makes sure that the user enters an index that isin range of the list; prints shopping_list again after item is removed; if the list is empty after the item is removed then it displays a message

compute total - once again checks if list is empty and displays a message; uses sum() to calculate the sum of the item_prices; also uses Decimal
"""
# Brandon Arroyo
# 10/02/2025

from decimal import Decimal, ROUND_HALF_UP
import time



def add_item():
  shopping_item = str(input("What item would you like to add? ")).title()
  shopping_list.append(shopping_item)

  price_input = input(f"What is the price of '{shopping_item}'? $")
  item_price = Decimal(price_input).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
  item_prices.append(item_price)

  print(f"'{shopping_item}' has been added to cart.")


def view_cart():
  if not shopping_list:
    print("Your shopping list is empty.")

  else:
    print("The contents of the shopping cart are:")

    for i in range(0, len(shopping_list)):
      print(f"{i+1}. {shopping_list[i]} - ${item_prices[i]:.2f}")


def remove_item():
  if not shopping_list:  # check if cart is empty first
    print("Your shopping cart is empty. Nothing to remove.")
    return

  view_cart()

  while True:
    removed_item_index = int(input("Which item would you like to remove? "))
    if removed_item_index < 1 or removed_item_index > len(shopping_list):
      print("Please enter a valid item number.")
      continue

    else:
      del shopping_list[removed_item_index - 1]
      del item_prices[removed_item_index - 1]
      print("Item removed.")

      if shopping_list:
        view_cart()

      else:
        print("Your shopping cart is now empty.")

      break


def compute_total():
  if not item_prices:
    print("Your shopping cart is empty.")

  items_total = sum(item_prices, Decimal("0.00"))
  print(f"Total price of items in shopping cart: ${items_total:.2f}")



print("\n|----- Welcome to The Shopping Cart -----|")
shopping_list = []
item_prices = []

while True:
  print("\nPlease select one of the following:")
  print("1. Add item")
  print("2. View cart")
  print("3. Remove item")
  print("4. Compute total")
  print("5. Quit")
  action = str(input("Please enter an action (1-5): "))

  if action == "1":
    add_item()

  elif action == "2":
    view_cart()

  elif action == "3":
    remove_item()

  elif action == "4":
    view_cart()
    compute_total()

  elif action == "5":
    break

  else:
    print("Please enter a valid action number.")

  time.sleep(2)


print("\nThank you. Goodbye")


