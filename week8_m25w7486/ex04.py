# Exercise 4 – Rectangle (ex04.py)
# created class with init to initialize and methods area and peremiter then created the object rect and printed
class Rectangle:
    def __init__(self, width,height):
        self.width=width
        self.height=height
    def area(self):
        return self.width*self.height
    def perimeter(self):
        return 2*(self.width+self.height)

w=float(input("Width (cm) :"))
h=float(input("Height (cm) :"))

rect=Rectangle(w,h)
print(f"Area: {rect.area():.2f} cm2")
print(f"Perimeter: {rect.perimeter():.2f} cm")