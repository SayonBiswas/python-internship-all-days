"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 12 **********************************

Problem statement: 
Given a list of words, return the kth unique word based on order of first appearance. 
If less than k unique words exist, return None.

hint- dont use set, it will remove the order of the elements.

sample input:
words = ["apple", "banana", "apple", "cherry", "banana", "date"]
k = 2

sample output:
"cherry"
"""

def unique_elements(li, target):
    unique = {}
    
    for key in li:
        if key in unique:
            unique[key] += 1
        
        else:
            unique[key] = 1
    
    unique_word = []
    
    for key in li:
        if unique[key] == 1:
            unique_word.append(key)
    
    if target <= len(unique_word):
        return unique_word[target - 1]
    
    else:
        return None

ele = input("Enter comma separated values: ")
li = [i.strip() for i in ele.split(",")]
print(li)

target = int(input("Enter the unique elements number: "))
print(f"The {target}th unique word present in the list {li} is {unique_elements(li, target)}")
