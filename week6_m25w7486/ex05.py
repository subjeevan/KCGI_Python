# Exercise 5 – Price with tax (ex05.py)
# created the function where it received two parameters one of the parementer has default value if not provided during function call

def price_with_tax(price, rate=0.1):
    tax=round(price*rate)
    total=price+tax
    print (f"with {rate:.0%} tax: {total} yen")     #:its formating instruction, .0 displays zero decimal places and % converts decimal to percentage

price=int(input("Price in yen:"))
price_with_tax(price)
price_with_tax(price,0.08)