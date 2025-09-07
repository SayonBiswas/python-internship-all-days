"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 9 **********************************

Problem statement: 
write a function to convert a given list to a dictionary.

sample input:
["name=Akasha", "age=30", "city=Hyderabad"], 

sample output:
{
    'name': 'Akasha',
    'age': 30,
    'city': 'Hyderabad'
}
"""
def list_input(li):
    ch = "y"
    while(ch == "y" or ch == "Y"):
        value = input("Enter the string: ")
        li.append(value)
        
        st = input("Enter Yes or No to continue: ")
        ch = st[0]

def list_to_dict(li):
    result = {}
    
    for item in li:
        if "=" in item:
            key, value = item.split("=")
            if value.isdigit():
                value = int(value)
            result[key] = value
    
    return result

li = []
list_input(li)
print(li)

print(list_to_dict(li))
