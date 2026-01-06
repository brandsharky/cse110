"""
Author: Brandon Arroyo
Date: 9/03/2025

This program will create a properly formatted ID badge
"""

print("\nPlease enter the following information: \n")

first_name = input("First name: ").capitalize()
last_name = input("Last name: ").upper()
email = input("Email Address: ").lower()
phone = input("Phone Number: ")
job = input("Job Title: ").title()
id_num = input("ID Number: ")

print("\nThe ID Card is: ")
print("--------------------------------------------------------")
print(f"{last_name}, {first_name}")
print(f"{job}")
print(f"ID: {id_num}\n")

print(f"{email}")
print(f"{phone}")
print("--------------------------------------------------------")


