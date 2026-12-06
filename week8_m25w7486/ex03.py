# Exercise 3 – Print a dog (ex03.py)
# created the class then created str method to return readable string and have_birthday to increase the age
class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"{self.name} ({self.age} years)"
    def have_birthday(self):
        self.age += 1

dog1=Dog("Rex",3)   #This creates object dog1 
dog2=Dog("Momo",5)
print(dog1)     #python automatically call the __str__ method
print(dog2)
print("After the Birthday :")
dog1.have_birthday() # this increase the object 1 age 
print(dog1)         # this prints again the using str but this time increased age
