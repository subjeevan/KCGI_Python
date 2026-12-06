# Exercise 10 – Café order (part 2)
# Store the prices of the three drinks
p1 = 300
p2 = 520
p3 = 350
# Display the café menu
print("--- KCGI Café ---")
print("1. Espresso      300 yen")
print("2. Matcha Latte  520 yen")
print("3. Orange Juice  350 yen")
# Ask the user to choose a drink and handle invalid input
try:
    choice = int(input("Choose a drink (1-3): "))
   # Set the selected drink and its price
    if choice == 1:
        drink = "Espresso"
        price = p1
    elif choice == 2:
        drink = "Matcha Latte"
        price = p2
    elif choice == 3:
        drink = "Orange Juice"
        price = p3
    else:
        drink = ""
        price = 0
        print("Invalid choice.")
    # Continue only if drink choice is valid
    if choice >= 1 and choice <= 3:
        print(f"You chose {drink}. Price: {price} yen")
        # Asks for quantity and handle invalid input
        try:
            quantity = int(input("Quantity (1-10): "))
            # Checks quantity is between 1 and 10
            if quantity < 1 or quantity > 10:
                print("Invalid quantity.")
            else:
                # Calculates and display the total price
                total = price * quantity
                print(f"Total: {total} yen")
                # Apply a 10% discount if the total is atleast 1000 yen
                if total >= 1000:
                    discount = round(total * 0.10)
                    total = total - discount
                    print(f"Discount (10 %): {discount} yen")
                # Displays final amount to pay
                print(f"To pay: {total} yen")
        # Handles the quantity input that is not a whole number
        except ValueError:
            print("Invalid quantity.")
# Handles the drink input that is not a whole number
except ValueError:
    print("Invalid choice.")
