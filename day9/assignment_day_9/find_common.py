"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 9 **********************************

Problem statement: 
write a function to find all common elements between two lists.
Don't set functions

sample input:
["apple", "banana", "cherry"]
["banana", "cherry", "date"]

sample output:
["banana", "cherry"]
"""
def list_input(li, size):
    ch = "y"
    
    for i in range(size):
        value = input("Enter the value: ")
        li.append(value)

def common_in_lists(li1, li2):
    result = []
    
    for i in li1:
        for j in li2:
            if i == j:
                result.append(i)
    
    return result

li1 = []
li2 = []

size1 = int(input("Enter the size of the first list: "))
list_input(li1, size1)
print(li1)

size2 = int(input("Enter the size of the second list: "))
list_input(li2, size2)
print(li2)

print(f"Common elements present in both the list is {common_in_lists(li1, li2)}")
