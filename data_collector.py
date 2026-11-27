from datetime import datetime  

print("Welcome to the interactive personal data collector!\n")

name = input("Please enter your name: ")
age = int(input("Please enter your age: "))
height = float(input("Please enter your height: "))
favourite_number = int(input("Please enter your favourite number: "))

print("\nThank You! Here is the information we collected:\n")
print(f"name: {name} (type: {type(name)}, memory address: {id(name)})")
print(f"age: {age} (type: {type(age)}, memory address: {id(age)})")
print(f"height: {height} (type: {type(height)}, memory address: {id(height)})")
print(f"favourite number: {favourite_number} (type: {type(favourite_number)}, memory address: {id(favourite_number)})")

current_year = datetime.now().year
birth_year = current_year - age

print("\nNote: input() returns text (str) by default, so age and favourite_number were converted to int, and height was converted to float.")
print(f"Your birth year is approximately: {birth_year} (based on your age of {age})\n")
print("Thank you for using the personal data collector. Keep exploring!")
