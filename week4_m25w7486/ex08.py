# Exercise 8 – Numbers until 0
# variable is declared and initalized to 0
count = 0
total_sum = 0
largest = 0
while True:
    number = int(input("Enter a positive number (0 to stop): "))
    if number == 0:   # if user entered 0 then it stops the loop and print the count, sum and largest number
        break        
    count += 1  # if number is not 0 then it will add 1 to count
    total_sum += number # if number is not 0 then it will add number to total_sum
    if number > largest:  #if number is greater than largest then it will assign number to largest
        largest = number
print(f"Count: {count}") 
print(f"Sum: {total_sum}")
print(f"Largest: {largest}")