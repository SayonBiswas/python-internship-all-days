"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Take a list of integers. Find the element that occurs more than n/2 times. 
If no such element exists, print "No Majority". 
where n is the number of elements in the list.


sample input:
Enter the number of element in the list (n): 5
1
2
3 
1 
1

sample output:
1

"""
li = []
n = int(input("Enter the number of element: "))

for i in range(n):
    num = int(input("Enter the number: "))
    li.append(num)

print(li)
print("\n")

length = len(li)
majority_count = n // 2
found = False

for i in range(n):
    count = 0
    for j in range(n):
        if li[i] == li[j]:
            count += 1
    if count > majority_count:
        print(f"\nMajority element: {li[i]}")
        found = True
        break

if (found == False):
    print("No Majority")

print("\n")
