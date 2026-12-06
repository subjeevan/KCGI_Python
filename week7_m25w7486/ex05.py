# Exercise 5 – Konbini snacks (ex05.py)
# Created a list of tuples then display all snacks then asked user to choose the snack and displaed the total cost for 3 
snacks = [
    ("Onigiri", 160),
    ("Melon Pan", 180),
    ("Green Tea", 140)
]
for name, price in snacks:
    print(f"{name} : {price} yen")
choice = int(input("Choose a snack (1-3): "))
name, price = snacks[choice - 1]
print(f"You chose {name}.")
total = price * 3
print(f"Three of them cost {total} yen.")
