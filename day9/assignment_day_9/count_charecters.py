"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 9 **********************************

Problem statement: 
write a function to return a dictionary with the count of each character in the given sentence.

sample input:
"apple"

sample output:
{
    'a': 1,
    'p': 2,
    'l': 1,
    'e': 1
}
"""
def count_letters(string):
    result = {}
    
    for letter in string:
        if letter in result:
            result[letter] += 1
        else:
            result[letter] = 1
    
    return result

text = input("Enter the text: ")
print(f"The occurence of each letter is as follows:")
print(count_letters(text))
