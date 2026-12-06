# Exercise 2 – Dogs that bark (ex02.py)
# we created the Dog class and created two methods one to initialize and another to print. 
class Dog:
    def __init__(self,name,age):    #we created the init method which is also called initializer and automatically called when we create object.
        self.name=name
        self.age=age
    def bark(self):
        print(f"{self.name} says: Woof!") 
dog1= Dog("Rex", 3)
dog2= Dog("Momo",5)
name=input("Name of your dog: ")
age=int(input("Age of your dog: "))
dog3= Dog(name,age)
dog1.bark()
dog2.bark()
dog3.bark()