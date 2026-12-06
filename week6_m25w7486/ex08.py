# Exercise 8 – The get_int() helper(ex08.py)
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
