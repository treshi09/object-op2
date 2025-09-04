import math

def circle_area(radius):
    return math.pi * radius * radius

def circle_perimeter(radius):
    return 2 * math.pi * radius

r = float(input("Enter the radius of the circle: "))

area = circle_area(r)
perimeter = circle_perimeter(r)

print("Area of the circle:", area)
print("Perimeter (Circumference) of the circle:", perimeter)
