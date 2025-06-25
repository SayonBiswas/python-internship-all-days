"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 13 **********************************

Problem statement: 
Write a function that takes a list of numbers and divides 100 by each. 
Skip any division by zero using exception handling.


sample input:
[25, 0, 10, -5]


sample output:
[4.0, 'error', 10.0, -20.0]

"""

def division_of_100(li):
    result = []
    
    for num in li:
        try:
            result.append(100 / num)
        
        except ZeroDivisionError:
            result.append('error')
    
    return result

ele = input("Enter comma separated values: ")
li = [int(i) for i in ele.split(",")]
print(li)

print(division_of_100(li))
