# Exercise 5 – Minutes to hours
# Gets the user input and convert it to integer
minutes = int(input("Number of minutes:"))

# calclates hours first then remaning minutes
hours = minutes // 60      # floor division // gives the hours
remaining_minutes = minutes % 60   # modulus % gives the remaining minutes.

# prints the all thevariable using fstring 
print(f"{minutes} minutes = {hours} hours and {remaining_minutes} minutes")
