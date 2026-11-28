import utils.transport
import utils.session
# Task
# Create a Student Management System using Python OOP concepts.
class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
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

    def calculate_result(self, *marks):
        if marks:
            self.mark = list(marks)

        if not self.mark:
            return "No mark available"

        total = sum(self.mark)
        average = total / len(self.mark)

        if average >= 80:
            grade = "A+"
        elif average >= 70:
            grade = "A-"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "F"

        return {
            "total": total,
            "average": round(average, 2),
            "grade": grade,
        }

    def get_student_type(self):
        return "The Good Student"





class UndergraduateStudent(Student):
    def __init__(self,name,student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def get_student_type(self): # Overriding method
        return "Undergraduate Student"

    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def get_student_type(self): # Overriding method
        return "The Best Student"

    def display_info(self):
        super().display_info()
        print(f"Research topic: {self.research_topic}")
    


s1 = Student("Rahim", "S101", "rahim@gmail.com", 20, "CSE")
s2 = UndergraduateStudent("Karim", "S102", "karim@gmail.com", 21, "CSE", "5th")
s3 = GraduateStudent(
    "Sakib", "S103", "sakib@gmail.com", 25, "EEE",
    "Artificial Intelligence"
)

print("===========Rahim student ================")
s1.display_info()
result = s1.calculate_result(40,47,67,98)
print(result)
print(s1.get_email())
print(s1.get_student_type())


print("===========Karim student ================")
s2.display_info()
result = s2.calculate_result(89,54,67,98)
print(result)
print(s2.get_email())
print(s2.get_student_type())

print("===========Sakib student ================")
s3.display_info()
result = s3.calculate_result(89,54,67,98,87)
print(result)
print(s3.get_email())
print(s3.get_student_type())

