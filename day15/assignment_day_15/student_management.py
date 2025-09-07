"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Create a class called Student with the following requirements:
- data members (attributes) (Initialized using __init__)
    name (str)
    roll_no (int)
    marks (dict): A dictionary where keys are subject names and values are marks (e.g., {"Math": 85, "English": 78})

    
- Methods to Implement
    1. display_info(self): Prints the student's name and roll number.
    2. add_mark(self, subject: str, mark: int): Adds or updates the mark for a given subject.
    3. calculate_average(self): Returns the average of all subject marks.
    4. get_grade(self): Returns the grade based on the average mark:
        90+ → "A"
        75-89 → "B"
        60-74 → "C"
        Below 60 → "D"
"""

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    
    def display_info(self):
        print(f"Name: {self.name}, Roll No.: {self.roll_no}")
    
    def add_marks(self, subject, mark):
        self.marks[subject] = mark
    
    def calculate_average(self):
        total_marks = 0
        number_of_marks = 0
        
        for subject in self.marks:
            total_marks += self.marks[subject]
            number_of_marks += 1
        
        return total_marks / number_of_marks
    
    def get_grade(self):
        avg = self.calculate_average()
        
        if avg >= 90:
            return "A"
        
        elif avg >= 75 and avg <= 89:
            return "B"
        
        elif avg >= 60 and avg <= 74:
            return "C"
        
        else:
            return "D"

student1 = Student("Rahul", 101, {"Maths": 85, "English": 78})
student1.display_info()
print(f"Marks: {student1.marks}")
student1.add_marks("Science", 88)
print(f"Average marks: {student1.calculate_average()}")
print(f"Grade: {student1.get_grade()}")
