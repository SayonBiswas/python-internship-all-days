"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 7 **********************************

Problem statement: 
Group items in a list by a specific attribute or property into a dictionary.


sample input:
fruits = {"red": "apple", "yellow": "banana", "red": "cherry", "purple": "grape"}


Sample Output:
{'red': ['apple', 'cherry'], 'yellow': ['banana'], 'purple': ['grape']}

"""
fruits = [("red", "apple"), ("yellow", "banana"), ("red", "cherry"), ("purple", "grape")]
result = {}

for color, fruit in fruits:
    if color not in result:
        result[color] = []
    result[color].append(fruit)


print(result)
