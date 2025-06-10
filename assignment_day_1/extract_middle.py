"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Input a string and print its middle character(s). If the length is even, print the two middle characters; if odd, print one.

sample input:
Enter a string: hello

sample output:
Middle character: l

"""
s = input("Enter a string: ")
l = len(s)
m = l // 2
if l % 2 == 0:
    res = s[m-1], s[m]
    print(f"Middle character: {res}")
else:
    res = s[m]
    print(f"Middle character: {res}")