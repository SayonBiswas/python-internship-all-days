"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
Take a string input (a sentence). Find the longest word in the sentence and print it.

Use only loop and conditional statements. don't use any built-in functions, like split.


sample input:
Enter a sentence: The quick brown fox jumped over the lazy dog
Enter a sentence: Python is a great programming language

sample output:
jumped
programming

"""
sentence = input("Enter a sentence: ")

length = 0
max_length = 0
word = ""
longest_word = ""

sentence += " "

for char in sentence:
    if char != " ":
        word += char
        length += 1
    else:
        if length > max_length:
            longest_word = word
            max_length = length
        length = 0
        word = ""

print(longest_word)
