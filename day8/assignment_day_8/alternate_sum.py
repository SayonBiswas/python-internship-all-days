"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Write a function that takes a list of integers, sum elements alternatively from start and end.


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
def list_input(li, size):
    for i in range(size):
        num = int(input("Enter the number: "))
        li.append(num)

def alternate_sum(li, size):
    i=0
    summ = 0

    while i <= (size//2):
        if i == size//2:
            if size % 2 != 0:
                summ += li[i]
        elif i < size // 2:
            summ += li[i] + li[size - 1 - i]
        i += 1
    return summ

li = []
size = int(input("Enter the size of the list: "))
list_input(li, size)

print(li)

res = alternate_sum(li, size)
print(f"Sum of elements present in the list is {res}")
