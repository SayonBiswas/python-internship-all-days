"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 13 **********************************

Problem statement: 
write a function that takes list of ages, filter only valid ages (integers between 0-120).
use filter function for this.

sample input:
[25, -5, 130, 90]


sample output:
[25, 90]

"""

def valid_ages(li):
    return list(filter(lambda age: 0 <= age <= 120, li))

ele = input("Enter comma separated ages: ")
li = [int(i) for i in ele.split(",")]
print(li)

print(f"Valid list of age between 0 - 120 is {valid_ages(li)}")
