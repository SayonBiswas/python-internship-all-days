"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 11 **********************************

Problem statement:
Write a Python program that checks whether two given strings are anagrams of each other.

Two strings are said to be anagrams if they:
    - Contain the same characters
    - Have the same frequency of each character
    - Are of equal length
    - But can be in different order

- learn and write both brute force and optimized code for the problem.
- calculate the time complexity for both the solution.


sample input:
str1 = Listen
str2 = Silent

str1 = Hello
str2 = World

sample output:
Anagram

Not Anagram

"""

# Method-1: By brute force method
def is_anagram_by_brute(text1, text2):
    if len(text1) == len(text2):
        return(sorted(text1) == sorted(text2))
    else:
        return False
    
    #The time complexity for the above code is O(n log n)



# Method-2: By optimized method(hash method)
def is_anagram_by_optimized(text1, text2):
    if len(text1) != len(text2):
        return False
    
    count = {}
    
    for ch in text1:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    
    for ch in text2:
        if ch in count:
            count[ch] -= 1
        else:
            return False
    
    for val in count.values():
        if val != 0:
            return False
    
    return True
    
    #The time complexity for the above code is O(n)



text1 = input("Enter a text: ")
text2 = input("Enter another text: ")

text1 = text1.lower()
text2 = text2.lower()
print("\n")

print("By brute force method")
if is_anagram_by_brute(text1, text2):
    print("Anagram")
else:
    print("Not Anagram")
print("\n")

print("Optimized method")
if is_anagram_by_optimized(text1, text2):
    print("Anagram")
else:
    print("Not Anagram")
print("\n")
