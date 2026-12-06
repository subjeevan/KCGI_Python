# Exercise 4 – Rectangle
# here user is asked for the width and height and converted them to float.
width = float(input("Width in meters: "))
height = float(input("Height in meters: "))

# calculation of the area and perimeter of the room.
area = width * height
perimeter = 2 * (width + height)

# printed the area and perimeter results with two decimal places.
print(f"Area: {area:.3f} m2")
print(f"Perimeter: {perimeter:.2f} m")
