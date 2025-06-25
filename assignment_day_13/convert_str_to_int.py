"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 13 **********************************

Problem statement: 
Write a function that converts a list of strings to integers using map(). 
Handle conversion errors using try inside a helper function.


sample input:
["10", "abc", "25", "4.5"]


sample output:
[10, 'error', 25, 'error']

"""

def list_to_int(li):
    def helper(s):
        try:
            return int(s)
        
        except ValueError:
            return 'error'
    
    return list(map(helper, li))

ele = input("Enter comma separated values: ")
li = [i.strip() for i in ele.split(",")]
print(li)

print(list_to_int(li))
