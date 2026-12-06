# Exercise 4 – Even or not (ex04.py)
# First we created the function which returns true if remainder become 0 and then get input from user. then result variable will
# call the function and pass the argument and get the bolleain value and its displayed and processed later
def is_even(n):
    if n % 2 ==0 :
        return True
    else:
        return False
number=int(input("Whole number: "))

result=is_even(number)
print(f"Is {number} even? {result}. ")
if is_even(number):
    print("You can split it into two equal parts.")
else:
    print("You cannot split it into two equal parts.")