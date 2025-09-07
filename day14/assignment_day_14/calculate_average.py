"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 14 **********************************

Problem statement: 
Given a CSV file student_marks.csv, Read the file using pandas and perform the following tasks:

1. write a function to calculate the average marks for each student.
2. Write a function and use pandas to print names of students who scored more than 90 marks.

"""

import pandas as pd

def average(data):
    data["average"] = (data["maths"] + data["science"] + data["computer"] + data["english"]) / 4
    return data[["first_name", "last_name", "average"]]

def highest_score(data):
    print("Highest marks scored by students is/are")
    
    for index, row in data.iterrows():
        
        name = row["first_name"]
        high_scores = {}
        
        for subject in ["maths", "science", "computer", "english"]:
            if row[subject] > 90:
                high_scores[subject] = row[subject]
        
        if high_scores:
            print(f"{name}: {high_scores}")

df = pd.read_csv("assignment_day_14/student_marks.csv")
print(df.to_string())

average_marks = average(df)
print(average_marks)

highest_score(df)
