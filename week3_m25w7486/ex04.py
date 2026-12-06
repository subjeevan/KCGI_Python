# Exercise 4 – Museum ticket
# Asks the user for their age and stores in age variable
age = int(input("Enter your age:- "))
# Choose the ticket price based on the age
if age < 6:
    print("Ticket Price : 0 Yen")
elif age <=12 :
    print("Ticket Price : 600 Yen")
elif age <=64 :
    print ("Ticket Price : 1200 Yen")  
else:
    print ("Ticket Price : 800 Yen")