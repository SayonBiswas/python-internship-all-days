"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 7 **********************************

Problem statement: 
Write a program that performs various set operations (union, intersection, difference) on two sets based on a specified operation parameter.


sample input:
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
operation = "symmetric_difference"

Sample Output:
{1, 2, 5, 6}

"""
set1 = set()
set2 = set()

n1 = int(input("Enter the number of elements: "))

for i in range(n1):
    num = int(input("Enter the number: "))
    set1.add(num)

print(set1)

n2 = int(input("Enter the number of elements of the second set: "))

for i in range(n2):
    num = int(input("Enter the number: "))
    set2.add(num)

print(set2)

operation = input("Enter the operation(Union, Intersection, Difference, Symmetric Difference): ")

if operation == ("union" or "Union"):
    result = set1 | set2

elif operation == ("intersection" or "Intersection"):
    result = set1 & set2

elif operation == ("difference" or "Difference"):
    result = set1 - set2

elif operation == ("symmetric difference" or "Symmetric Difference"):
    result = set1 ^ set2

else:
    print("Invalid operation")

print(f"The result is {result}")
