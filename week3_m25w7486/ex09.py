# Exercise 9 – Café order (part 1)
# Stores the prices of the three drinks in 3 variables
p1 = 300
p2 = 520
p3 = 350
# Displays the café menu
print("--- KCGI Café ---")
print("1. Espresso      300 yen")
print("2. Matcha Latte  520 yen")
print("3. Orange Juice  350 yen")
# Asks user to choose a drink and handle invalid input
try:
    choice = int(input("Choose a drink (1-3): "))
    # Checks selected drink and display its price
    if choice == 1:
        print(f"You chose Espresso. Price: {p1} yen")
    elif choice == 2:
        print(f"You chose Matcha Latte. Price: {p2} yen")
    elif choice == 3:
        print(f"You chose Orange Juice. Price: {p3} yen")
    else:
        print("Invalid choice.")
# Handles input that is not a whole number
except ValueError:
    print("Invalid choice.")
