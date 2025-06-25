"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 13 **********************************

Problem statement: 
write a function that takes a list of keys, retrieve values from a given dictionary. 
Use exception handling to return 'key error' if key is missing.


sample input:
keys: ['a', 'b', 'x']
dictionary: {'a': 1, 'b': 2}


sample output:
[1, 2, 'key error']

"""

def values_from_dict(keys, dictionary):
    result = []
    
    for key in keys:
        try:
            result.append(dictionary[key])
        
        except KeyError:
            result.append('key error')
    
    return result

keys = ['a', 'b', 'x']
dictionary = {'a': 1, 'b': 2}

print(keys)
print(dictionary)

print(values_from_dict(keys, dictionary))
