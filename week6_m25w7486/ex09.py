# Exercise 9 – The get_int_in_range() helper (ex09.py)
# get_int() asks until the user types a whole number
def get_int(prompt):
    while True:
        try:
            number = int(input(prompt))
            return number
        except ValueError:
            print("Please enter a whole number.")
 
quantity1 = get_int("How many coffees? ")
quantity2 = get_int("How many cakes? ")
print(f"You ordered {quantity1+quantity2} items.")
# get_int() asks until the number is whole and in range
def get_int(prompt, low, high):
    while True:
        try:
            number = int(input(prompt))
            if number >= low and number <= high:
                return number
            print(f"Please enter {low} to {high}.")
        except ValueError:
            print("Please enter a whole number.")

# Get cafe rating (1 to 5)
stars = get_int("Rate the cafe (1-5): ", 1, 5)

# Get table number (1 to 12)
table = get_int("Table number (1-12): ", 1, 12)

print(f"Thank you! Table {table} gave {stars} stars.")