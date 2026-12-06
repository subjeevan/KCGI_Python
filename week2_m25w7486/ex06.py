# Exercise 6 – Price with tax
# gets user input and converts it to integer.
price = int(input("Price without tax (yen): "))

# Calculation of tax
tax = round(price * 0.10)

# Print the result
print(f"tax : {tax} yen")
print(f"price with tax : {price + tax}  yen")