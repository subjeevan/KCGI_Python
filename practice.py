class MenuItem:
    def __init__(self, item_id, name, category, price,
                 rating, available):
        self.item_id = item_id
        self.name = name
        self.price = price
        # ... category, rating, available
 
    def __str__(self):
        return f"{self.name} - {self.price} yen"
class Drink(MenuItem):
    def __init__(self, item_id, name, category, price,
                 rating, available, size):
        self.size = size
 
    def __str__(self):
        return f"{super().__str__()}, size {self.size}"
 
espresso = Drink(1, "Espresso", "Coffee", 300, 4.4, True, "Ssd")
print(espresso)
