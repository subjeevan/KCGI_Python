# Exercise 10 – Shop bill (part 2)
#First created variable and store the input from user and converted the data type to integer for price and quantity
item=(input("Item name:"))
unit_price=int(input("Unit price (yen):"))
quantity=int(input("Quantity:"))

#Calculated the subtotal using formula
subtotal=unit_price*quantity
tax=subtotal*0.10
total=subtotal+tax

# Printed the result using fstring
print("=" * 30)   #prints 30 equal signs
print("RECEIPT")
print(f"Item:      {item.title()}")
print(f"Price:     {unit_price} yen x {quantity}")
print(f"Subtotal:  {subtotal} yen")
print(f"Tax (10%): {tax:.2f} yen")
print(f"Total:     {total:.2f} yen")
print("=" * 30)
print("Thank you!")