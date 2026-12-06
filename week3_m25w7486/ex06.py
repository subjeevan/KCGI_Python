# Exercise 6 – Leap year
# Asks the user to enter a year and stores it in a variable
year = int(input("Enter a year: "))
# Checks whether the year is a leap year
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    days = 366
    print(f"{year} is a leap year.")
else:
    days = 365
    print(f"{year} is not a leap year.")
