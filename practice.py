def save_order(line):
    with open("orders.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
 
while True:
    name = input("Customer name (Enter = stop): ")
    if name == "":
        break
    drink = input("Drink: ")
    save_order(f"{name},{drink}")
    print("Order saved.")
