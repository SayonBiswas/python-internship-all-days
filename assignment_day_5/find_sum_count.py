"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Given a tuple of integers and an integer K, count the number of pairs whose sum is divisible by K.

sample input:
Enter the number of element in the list: 5
2 
3 
4 
6 
8
Enter the value of K: 4

sample output:
3 #(2,6), (4,8), (8,4)

"""
li = []
n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the number: "))
    li.append(num)

print(li)

k=int(input("Enter an integer as divisor: "))

count=0
summ = 0

for i in range(n):
    for j in range(i + 1, n):
        summ = li[i] + li[j]
        if i != j and summ % k == 0:
            print(f"({li[i]}, {li[j]})")
            count += 1

print(f"Total divisible pairs: {count}")
