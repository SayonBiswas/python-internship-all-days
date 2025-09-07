"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 14 **********************************

Problem statement:

Read the given text files.
    1. Find all the words which contains 'uu' in the file (sowpods.txt).
    3. Print words in the file contains all the vowels.
    4. Print all palindrome words in the file. 
        Hint- you can write a palindrome method and return true if a given word palindrome else false. 
        Keep passing all the words one by one to the method
    5. Print the longest palindrome in sowpods.txt
    6. print the words that are in sonnet_words.txt but not in sowpods.txt

write separate functions for each of the above tasks and call them in the main function.
"""

def read_file(filename):
    with open(filename, "r") as file:
        words = file.readlines()
    return words

def find_uu(filename):
    result = [word for word in filename if "uu" in word.lower()]
    
    return result

def find_vowels(filename):
    vowels = "aeiou"
    result = []
    
    for word in filename:
        if word.lower() in vowels:
            result.append(word)
            
    return result

def find_palindrome(words):
    if words == words[::-1]:
        return words

def find_all_palindrome(filename):
    result = []
    
    for word in filename:
        if find_palindrome(word):
            result.append(word)
    
    return result

def find_longest_palindrome(filename):
    palindromes = find_all_palindrome(filename)
    
    if palindromes:
        return max(palindromes)

def find_unique(filename1, filename2):
    result = []
    
    for word in filename1:
        if word not in filename2:
            result.append(word)
    
    return result

sowpods = read_file("assignment_day_14/sowpods.txt")
print(sowpods)
print("\n")

sonnet = read_file("assignment_day_14/sonnet_words.txt")
print(sonnet)
print("\n")

# Task 1: To find the word with uu in it
print("word with uu")
print(find_uu(sowpods))
print("\n")

# Task 2: To find the word with all the vowels
print("word with all the vowels")
print(find_vowels(sowpods))
print("\n")

# Task 3: To find all the palindrome words present in the file
print("all the palindrome words")
print(find_all_palindrome(sowpods))
print("\n")

# Task 4: To find the longest palindrome present in the file
print("longest palindrome")
print(find_longest_palindrome(sowpods))
print("\n")

# Task 5: To find the unique word present in sonnet file but not in sowpods file
print("unique word present in sonnet file but not in sowpods file")
print(find_unique(sonnet, sowpods))
print("\n")
