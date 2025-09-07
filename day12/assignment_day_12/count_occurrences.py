"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 12 **********************************

Problem statement: 
Given a sorted list with duplicates, count how many times a target number appears using binary search.


sample input:
arr = [1,2,2,2,3,4]
target = 2

sample output:
3

"""

def count_binary(li, key):
    low = 0
    high = len(li) - 1
    first = last = -1
    
    while(low <= high):
        mid = (low + high) // 2
        
        if li[mid] == key:
            first = mid
            high = mid - 1
        
        elif li[mid] > key:
            high = mid - 1
        
        else:
            low = mid + 1
    
    if first == -1:
        return 0
    
    low = 0
    high = len(li) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if li[mid] == key:
            last = mid
            low = mid + 1
        
        elif li[mid] > key:
            high = mid - 1
        
        else:
            low = mid + 1
    
    return last - first + 1

ele = input("Enter comma separated values: ")
li = [int(i) for i in ele.split(",")]
print(li)

key = int(input("Enter the target element: "))

res = count_binary(li, key)
print(f"The number of target element {key} present in the list {li} is {res}")
