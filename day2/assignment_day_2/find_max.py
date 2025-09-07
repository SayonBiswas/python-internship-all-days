"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 2 **********************************

Problem statement: 
Take three numbers and print the largest one using only if-else (no built-in functions like max()).

sample input:
Enter numbers: 12, 45, 33  

sample output:
Largest number is: 45  

"""
no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
no3 = int(input("Enter third number: "))
if(no1 == no2 and no2 == no3 and no3 == no1):
    print("All the three numbers are equal")
else:
    if(no1 > no2 and no1 > no3):
        print(f"Largest number is: {no1}")
    elif(no2 > no1 and no2 > no3):
        print(f"Largest number is: {no2}")
    else:
        print(f"Largest number is: {no3}")
