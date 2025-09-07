"""
************************* Python internship 2025 *****************************
************************* Assignment Day-1 ***********************************

Problem statement: Take two numbers and an operator (+, -, , /) as input. Perform the operation and print the result.

sample input:
Enter first number: 8  
Enter second number: 2  
Enter operator (+, -, *, /): *

sample output:
The result is: 16

"""
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
operators = input("Enter operator (+, -, *, /): ")
if operators == '+':
    res = a + b
elif operators == '-':
    res = a - b
elif operators == '*':
    res = a * b
elif operators == '/':
    res = a / b
else:
    print("Wrong choice")
print(f"The result of {a} {operators} {b} is {res}")