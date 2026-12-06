# Exercise 4 – Multiplication table
# get input from user and store it in variable n then in range start from 1 until 10 and 
# inside loop print the multiplication until 10
n=int(input("Which table? "))
for i in range (1,11): 
    print (f"{n} x {i} = {n*i}")