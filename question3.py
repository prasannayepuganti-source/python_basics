
from dataclasses import dataclass

# Create Student class
@dataclass
class Student:
    student_id: int
    student_name: str
    age: int
    department: str
    year_of_study: int


# Create Student object
student1 = Student(
    101,
    "Prasanna",
    19,
    "BCA",
    1
)

# Display student profile
print("----- Student Profile -----")

print("Student ID:", student1.student_id)
print("Student Name:", student1.student_name)
print("Age:", student1.age)
print("Department:", student1.department)
print("Year of Study:", student1.year_of_study)
