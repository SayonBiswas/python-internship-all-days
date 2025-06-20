"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 10 **********************************

Problem statement: 
Write a function that takes a dictionary of student names and scores, and returns a list of names sorted by their scores.

sample input:
{"Akasha": 85, "Rahul": 90, "Priya": 78}

sample output:
['Priya', 'Akasha', 'Rahul']
"""

def sorted_list(dictionary):
    student_list = []
    
    for name in dictionary:
        student_list.append((name, dictionary[name]))

    for i in range(len(student_list)):
        for j in range(i + 1, len(student_list)):
            if student_list[i][1] > student_list[j][1]:
                student_list[i], student_list[j] = student_list[j], student_list[i]

    sorted_names = [name for name, score in student_list]
    return sorted_names


student = {"Akasha": 85, "Rahul": 90, "Priya": 78}
print(student)
print(f"Sorted list of student based on their marks is {sorted_list(student)}")

