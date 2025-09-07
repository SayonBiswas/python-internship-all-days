"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
Write a function that takes a sentence as input and returns a list of all words that start and end with a vowel.

sample input:
Enter a sentence: apple banana orange avocado
Enter a sentence: umbrella igloo octopus
Enter a sentence: Anna and Eve are outside in India

sample output:
['apple', 'orange', 'avocado']
['umbrella', 'igloo', 'octopus']
['Anna', 'Eve', 'outside', 'in', 'India']
"""
def list_of_vowel(sentence):
    vowel = "AEIOUaeiou"
    result = []
    words = sentence.split()
    
    for word in words:
        if word[0] in vowel and word[-1] in vowel:
            result.append(word)
    
    return result

sentence = input("Enter a sentence: ")
print(f"Number of vowels present in the sentence is {list_of_vowel(sentence)}")
