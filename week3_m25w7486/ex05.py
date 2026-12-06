# Exercise 5 – Score to grade
# Asks the user to enter a score and stores it in a variable
score = int(input("Enter your score (0-100): "))
# Check whether the score is within the valid range
if score < 0 or score > 100:
    print("Invalid score. It must be between 0 and 100.")
else:
    # Choose the grade based on the score
    if (score >= 90):
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif (score >= 70):
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    # Display the grade
    print(f"Your grade is {grade}.")
