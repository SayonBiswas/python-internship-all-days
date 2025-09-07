"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Given a list of integers, sum elements alternatively from start and end.

hint: use while loop with two pointers start and end.


sample input:
Enter the number of element in the list (n): 5
1
2 
3
4
5

sample output:
15  # (1 + 5) + (2 + 4) + 3 = 6 + 6 + 3 = 15

"""
li = []
n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the number: "))
    li.append(num)

print(li)

i=0
summ = 0

while i <= (n//2):
    if i == n//2:
        if n % 2 != 0:
            summ += li[i]
    elif i < n // 2:
        summ += li[i] + li[n - 1 - i]
    i += 1

print(f"Sum is {summ}")
