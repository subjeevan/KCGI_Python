# Exercise 2 – Positive, negative or zero
# Asks the user to enter a number, including decimals
number = float(input("Enter a number: "))
# Check whether the number is positive
if number > 0:
    print(f"Number {number} is Positive")
elif number < 0 :
    print(f"Number {number} is negative")
else:
    print ("Number is Zero")