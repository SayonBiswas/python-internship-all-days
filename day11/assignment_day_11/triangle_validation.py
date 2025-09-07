"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 11 **********************************

Problem statement:
Write a function that takes three sides of a triangle as input and performs the following tasks:
1. Check if the sides form a valid triangle.
2. Classify the triangle as one of the following types (if valid):
    Equilateral - All sides are equal
    Isosceles - Two sides are equal
    Right angled - Follows the Pythagorean Theorem
    Scalene - All sides are different
3. If the triangle is valid and right-angled, compute and print the radius of the circumcenter.
Otherwise, print -1.


sample input:
a = 3
b = 4
c = 5

sample output:
output:
valid
Rightangled
2.5

"""

def classify_triangle(a, b, c):
    if (a + b > c) and (a + c > b) and (b + c > a):
        print("Valid Triangle")
        triangle_type = ""
        
        if a == b == c:
            print("It is an Equilateral Triangle")
        
        elif (a == b) or (b == c) or (a == c):
            print("It is an Isosceles Triangle")
        
        elif (a**2 + b**2 == c**2) or (b**2 + c**2 == a**2) or (a**2 + c**2 == b**2):
            print("It is a Right-Angled Triangle")
            hypotenuse = max(a, b, c)
            radius = hypotenuse / 2
            print(f"Circumcenter radius is {radius}")
        
        else:
            print("It is a Scalene Triangle")
    
    else:
        print("Invalid Triangle")
        print(-1)

side1 = int(input("Enter the first side of the triangle: "))
side2 = int(input("Enter the second side of the triangle: "))
side3 = int(input("Enter the third side of the triangle: "))

classify_triangle(side1, side2, side3)
