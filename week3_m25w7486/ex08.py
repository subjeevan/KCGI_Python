# Exercise 8 – Safe number input
# Asks for espressos user wants and stores in cups variable with exception handling for non-integer input
try:
    cups = int(input("How many espressos? "))
    # Calculate and display the price
    print(f"{cups} espressos cost {cups * 300} yen.")
# Handle input that cannot be converted to a whole number
except ValueError:
    print("Sorry, please type a whole number, like 2.")
# Displays the final message
print("Thank you for visiting KCGI Café.")
