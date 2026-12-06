#Exercise 1 – Even or odd
# First gets the user input and store in variable
number=int(input("Enter a whole number: "))
check=number % 2
print(check)
if check == 0:    # using modulus operator to check if the number is even
    print(f"{number} is even.")
else:                  # otherwise, the number is odd
    print(f"{number} is odd.")