# Exercise 5 – Countdown 
# Ask the user the number and store it in a variable
countdown=int(input("Start the countdown from: "))
while countdown>0: # if countdown is greater than 0 
    print(countdown)
    countdown-=1 # countdown will be reduced by 1
print("Your noodles are ready!")