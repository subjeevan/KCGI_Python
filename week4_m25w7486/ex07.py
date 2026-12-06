# Exercise 7 – Guess the number (ex07.py)
# create two variable and store default value
secret = 7
attempts = 0
while True:
    guess = int(input("Guess the number (1-10): "))
    attempts += 1 # increment the attempt by 1 for each guess
    if guess < secret:    
        print("Too low. Try again.")
    elif guess > secret:
        print("Too high. Try again.")
    else:
        print(f"Correct! You needed {attempts} attempts.")
        break