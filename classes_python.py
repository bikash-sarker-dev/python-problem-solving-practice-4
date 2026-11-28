# Task
# Create a Student Management System using Python OOP concepts.
class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id,
        self.__email = email,
        self.age = age,
        self.department = department
        self.mark = []


    def get_email(self): # private email access
       return self.__email


    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Student Id: {self.student_id}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

    def calculate_result(self):



s1 = Student("Rahim", "S101", "rahim@gmail.com", 20, "CSE")
s1.display_info()