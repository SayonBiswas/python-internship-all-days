"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 9 **********************************

Problem statement: 
write a function to remove duplicates but keep the original order from a list of integers, 

sample input:
[1, 2, 2, 3, 4, 4, 5]

sample output:
[1, 2, 3, 4, 5]
"""
def unique_list(li):
    result = []
    for num in li:
        if num not in result:
            result.append(num)
    
    return result

value = input("Enter comma separated values: ")

li = [int(i) for i in value.split(",")]

print(li)

print(f"List of unique elements is {unique_list(li)}")
