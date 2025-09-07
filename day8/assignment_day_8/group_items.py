"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 7 **********************************

Problem statement: 
write a function to group items in a list by a specific attribute or property into a dictionary.


sample input:
fruits = {"red": "apple", "yellow": "banana", "red": "cherry", "purple": "grape"}


Sample Output:
{'red': ['apple', 'cherry'], 'yellow': ['banana'], 'purple': ['grape']}

"""
def group_items(li):
    result = {}
    
    for color, fruit in li:
        if color not in result:
            result[color] = []
        result[color].append(fruit)
    
    return result

fruits = [("red", "apple"), ("yellow", "banana"), ("red", "cherry"), ("purple", "grape")]
print(group_items(fruits))
