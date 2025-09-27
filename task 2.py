# Program that helps students with geometry formulas
# Import the math module
import math

print("----User input----")
radius = float(input("Enter circle radius: "))

# Write a function circle_area(radius) that returns the area of a circle
def circle_area(radius):
    return math.pi * radius ** 2

# Write a function circle_circumference(radius) that returns the circumference of a circle
def circle_circumference(radius):
    return 2 * math.pi * radius

# Write a function geometry_report(radius) that prints:
# Circle with radius 5, 
# Area = 78.54
# Circumference = 31.42
def geometry_report(radius):
    area = circle_area(radius)
    circumference = circle_circumference(radius)
    print(f"Circle with radius {radius}:")
    print(f"Area = {area:.2f}")
    print(f"Circumference = {circumference:.2f}")
geometry_report(radius)