# Simple Python code example
import math

# Greeting
name = input("What's your name? ")
print(f"Hello, {name}! Welcome to Python programming.")

# Calculate area of a circle
radius = float(input("Enter the radius of a circle: "))
area = math.pi * radius ** 2

print(f"The area of a circle with radius {radius} is: {area:.2f}")

# Simple list operations
numbers = [1, 2, 3, 4, 5]
print(f"Numbers: {numbers}")
print(f"Sum of numbers: {sum(numbers)}")
print(f"Largest number: {max(numbers)}")