# Exercise 9 – Shop bill (part 1)
#First created the variable and stored input from user and conver the data type to integer for price and quantity
item=(input("Item name:"))
unit_price=int(input("Unit price (yen):"))
quantity=int(input("Quantity:"))

#Calculated the subtotal using formula
subtotal=unit_price*quantity
print("Item :",item)

# Printed the result using fstring
print(f"Subtotal: {quantity} x {unit_price} yen= {subtotal} yen")