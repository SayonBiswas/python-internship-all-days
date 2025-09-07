"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
Take an large integer input.Keep adding its digits until the sum becomes a single digit.
Print the final single digit.


sample input:
Enter a large integer: 9876543210

sample output:
9

"""
num = int(input("Enter a large integer: "))

c = 0
sum = 0

while (num > 0):
    c += (num % 10)
    num = num // 10

while(c > 0):
    sum += (c % 10)
    c = c // 10

print(sum)
