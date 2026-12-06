# Exercise 9 – Campus kiosk: valid choice
# Display the menu and uses while loop to ask the user to choose an item and handle invalid input
print ("=== Campus Kiosk ===")
print ("1. Rice ball    150 yen")
print ("2. Sandwich     280 yen")
print ("3. Green tea    120 yen")
print ("4. Banana       100 yen")  
print ("5. Cookie       90 yen")
while True: # creates loops and it will run until break is called
    try :
        selection=int(input("Choose an item (1-5):"))
        if selection ==1:
            print("You choose Item 1")
            break
        elif selection ==2:
            print("You choose Item 2")
            break
        elif selection > 3:
            print("You choose Item 3")
            break
        elif selection ==4:
            print("You choose Item 4")
            break
        elif selection ==5:
            print("You choose Item 5")
            break
        else:
            print ("Please choose a number from 1 to 5.")
    except ValueError:
        print ("Please enter a whole number.")