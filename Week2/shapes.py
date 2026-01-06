"""
Brandon Arroyo
09/10/2025
"""
import math



print("All INPUTS ARE IN cm\n")

square_length = float(input("Side Length of Square: "))
square_area = square_length ** 2
print(f"Area of square: {square_area} cm^2")
print(f"                {square_area/10000} m^2\n")

rectangle_length = float(input("Rectangle Length: "))
rectangle_width = float(input("Rectangle Width: "))
rectangle_area = rectangle_length * rectangle_width
print(f"Area of rectangle: {rectangle_area} cm^2")
print(f"                   {rectangle_area/10000} m^2\n")

radius = float(input("Circle Radius: "))
circle_area = math.pi * radius ** 2
print(f"Area of Circle: {circle_area:.3f} cm^2")
print(f"                {circle_area/10000:.3f} m^2")


