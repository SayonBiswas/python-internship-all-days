"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 4 **********************************

Problem statement: 
Given a number n, find the sum of all numbers between 1 and n which are divisible by 3 or 5.


sample input:
Enter value of n: 10


sample output:
sum of numbers divisible by 3 or 5: 33  # 3+5+6+9+10 = 33
"""
li = []

n = int(input("Enter the number of elements: "))

for i in range(1, n+1):
    li.append(i)

sum = 0
for num in li:
    if num % 3 == 0 and num % 5 == 0:
        sum += num
    elif num % 3 == 0:
        sum += num
    elif num % 5 == 0:
        sum += num

print(f"Sum of numbers divisible by 3 or 5: {sum}")
print("\n")