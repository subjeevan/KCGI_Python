# Exercise 10 – Campus kiosk: order loop
# Display the menu and uses while loop to ask the user to choose an item and handle invalid input
print ("=== Campus Kiosk ===")
print ("1. Rice ball    150 yen")
print ("2. Sandwich     280 yen")
print ("3. Green tea    120 yen")
print ("4. Banana       100 yen")  
print ("5. Cookie       90 yen")
print("0. Finish the order")
item_count = 0
total_price = 0
while True: # creates loops and it will run until break is called
    try:  # 
        selection = int(input("Choose an item (0-5): "))  
        if selection == 0:
            break
        elif selection == 1:
            print("Added: Rice ball (150 yen)")
            item_count += 1
            total_price += 150
        elif selection == 2:
            print("Added: Sandwich (280 yen)")
            item_count += 1
            total_price += 280
        elif selection == 3:
            print("Added: Green tea (120 yen)")
            item_count += 1
            total_price += 120
        elif selection == 4:
            print("Added: Banana (100 yen)")
            item_count += 1
            total_price += 100
        elif selection == 5:
            print("Added: Cookie (90 yen)")
            item_count += 1
            total_price += 90
        else:
            print("Please choose a number from 0 to 5.")            
    except ValueError:
        print("Please enter a whole number.")

print(f"You ordered {item_count} items.")
print(f"Total: {total_price} yen")