""" 
************************* Python internship 2025 *****************************
************************* Assignment Day-1 ***********************************

Problem statement: Prompt the user to enter the diameter of a circle, then calculate and display its circumference.
Sample Input:
Enter the diameter of the circle: 10

sample Output:
The circumference of the circle is: 31.42

(Assuming π ≈ 3.1416 and rounding to 2 decimal places)
"""
dia = int(input("Enter the diameter: "))
rad = dia / 2
circumference = 2 * 3.1416 * rad
print(f"The circumference of the circle of diameter {dia} is {circumference}")