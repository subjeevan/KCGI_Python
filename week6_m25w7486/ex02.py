# Exercise 2 – Square of a number (ex02.py)
# function is created which does the calclation inside and returns the value and used later on for calculation
def square(n):
    sq=n*n
    return sq
number=int(input("Whole number: "))
result=square(number)
print(f" {number} squared is {result}. ")
print(f"square(3) + square(4) = {square(3) + square(4)}")