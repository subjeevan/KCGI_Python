# Exercise 7 – Stationery price table (ex07.py)
# created dictonary then asked user input and added it to dictonary then used for loop to print all data and created total and printed
dict={"pen": 150, "notebook": 280, "eraser": 90, "ruler": 210}
new=input("New Item: ")
price=int(input("Price: "))
dict[new]=price
print("--- Price table ---")
total=0
for name,price in dict.items():
    print(f"{name}: {price} yen")
    total=total+price
print("-------------------")
print(f"One of each:{total} yen ")