# Exercise 3 – Area of two rooms (ex03.py)
# function will get two parameters and return the value my multiplying it and later same function will be called to calculate
#two times

def rectangle_area(width,height):
    area=width*height
    return area

w1=float(input("Width of room 1 (m):"))
f1=float(input("Length of room 1 (m):"))
w2=float(input("Width of room 2 (m):"))
f2=float(input("Length of room 2 (m):"))
room1=round(rectangle_area(w1,f1),2)
room2=round(rectangle_area(w2,f2),2)
total=room1+room2
print(f"Room 1: {room1:.2f} m2")
print(f"Room 2: {room2:.2f} m2")
print(f"Total {total:.2f} m2")