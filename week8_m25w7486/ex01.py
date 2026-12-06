# Exercise 1 – Dog class  (ex01.py)
# we created the dog class and using init method  initialized the name and age attributes. then created two objects using dog class
#then printed.
class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age

dog1= Dog("Rex", 3)
dog2= Dog("Momo",5)

print(f"{dog1.name} is {dog1.age} years old.")
print(f"{dog2.name} is {dog2.age} years old.")