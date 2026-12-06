# Exercise 7 – Café staff login
# Stores correct username and password in variable
c_username = "barista"
c_password = "Latte2026"
# Asks user to enter their login details
username = input("Username: ")
password = input("Password: ")
# Checks the username without checking letter case and checks exact password
if username.lower() == c_username and password == c_password:
    print("Welcome, barista!")
else: # Gives error message
    print("Login failed.")
