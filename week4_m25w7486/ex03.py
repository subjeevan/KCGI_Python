# Exercise 3 – Sum from 1 to n
# ask the user to enter a whole number and store it in variable n
n=int(input("Enter a whole number: "))
total=0
for i in range(1,n+1): # first is assigned 1 then second is updated to 2 and so on until it reaches n+1
    total+=i
print(f"The sum from 1 to {n} is {total}")