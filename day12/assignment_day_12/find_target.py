"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 12 **********************************

Problem statement: 
Implement a function that returns the index of an element in a sorted list using binary search. If not found, return -1.


sample input:
arr = [1, 3, 5, 7, 9]
target=7

sample output:
3

"""

def index_element(li, key):
    low = 0
    high = len(li) - 1
    index = -1
    
    while(low <= high):
        mid = (low + high) // 2

        if li[mid] == key:
            index = mid
            break
        
        elif li[mid] > key:
            high = mid - 1
        
        else:
            low = mid + 1
    
    return index

ele = input("Enter comma separated values: ")
li = [int(i) for i in ele.split(",")]
print(li)

key = int(input("Enter the target element: "))
res = index_element(li, key)

print(f"The index of element {key} present in the list {li} is {res}")
