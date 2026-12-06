# Exercise 6 – The largest of three (ex06.py)
# we created function which takes 3 arguments and process it and return the value
def largest(a, b, c):
    if a >= b and a >= c:
        result = a
    elif b >= a and b >= c:
        result = b
    else:
        result = c
    return result
num1=int(input("First number: "))
num2=int(input("Second number: "))
num3=int(input("Third number: "))
result=largest(num1,num2,num3)
print(f"The largest is {result}.")