from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, email):
        self.__name = name
        self.__email = email
    
    def get_name(self):
        return self.__name
    
    def get_email(self):
        return self.__email
    
    @abstractmethod
    def display_details(self):
        pass

class Student(Person):
    def __init__(self, name, email, roll_no):
        super().__init__(name, email)
        self.__roll_no = roll_no
    
    def display_details(self):
        print(f"Name: {self.get_name()} \nEmail: {self.get_email()} \nRoll No.: {self.__roll_no}")

class Professor(Person):
    def __init__(self, name, email, employee_id):
        super().__init__(name, email)
        self.__employee_id = employee_id
    
    def display_details(self):
        print(f"Name: {self.get_name()} \nEmail: {self.get_email()} \nEmployee ID: {self.__employee_id}")

def display(obj):
    obj.display_details()

class Course:
    def __init__(self, course_code, title):
        self.__course_code = course_code
        self.__title = title
        self.__students = []
        self.__professor = None
    
    def add_student(self, student):
        if isinstance(student, Student):
            self.__students.append(student)
    
    def assign_professor(self, prof):
        if isinstance(prof, Professor):
            self.__professor = prof
    
    def get_course_summary(self):
        print("-" * 30)
        print(f"Course Code: {self.__course_code}")
        print(f"Title: {self.__title}")
        print("\n")
        print("Student enrolled in the course: ")
        for stud in self.__students:
            display(stud)
            print("-" * 15)
        
        print("\n")
        print("Professor assigned to the course:")
        if self.__professor != None:
            display(self.__professor)
        else:
            print("Professor not assigned")
        print("-" * 30)
    print("\n")

class Department:
    def __init__(self, name):
        self.__name = name
        self.__courses = []
    
    def add_course(self, course):
        if isinstance(course, Course):
            self.__courses.append(course)
    
    def list_courses(self):
        for sub in self.__courses:
            print(f"Course Code: {sub.__course_code} \n Course Title: {sub.__title}")
    print("-" * 30)

cs_dept = Department("Computer Science")

s1 = Student("Alice", "alice@example.com", "CS101")
s2 = Student("Bob", "bob@example.com", "CS102")
p1 = Professor("Dr.Smith", "smith@example.com", "EMP987")

course = Course("CS200", "Data Structures")
cs_dept.add_course(course)

course.assign_professor(p1)
course.add_student(s1)
course.add_student(s2)

course.get_course_summary()
