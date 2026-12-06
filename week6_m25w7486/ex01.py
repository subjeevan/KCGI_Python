# Exercise 1 – Greeting function (ex01.py)
#Function with parameter created which receives arguments while calling the function
def greet(name):
    print(f"Hello, {name}! Welcome to KCGI.")

name=(input("Your name:"))
friend_name=(input("Friend's name:"))
greet(name)
greet(friend_name)