
# Student Profile Management System

students = []
student_names = []

while True:

    print("\n===== Student Registration =====")

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    year = int(input("Enter Year of Study: "))

    # Check admission eligibility
    if age >= 17:
        print("\nStudent is eligible for admission.")

        # Store student details
        student = {
            "Student ID": student_id,
            "Student Name": name,
            "Age": age,
            "Department": department,
            "Year of Study": year
        }

        students.append(student)
        student_names.append(name)

        print("\nStudent Profile:")
        print("Student ID:", student_id)
        print("Student Name:", name)
        print("Age:", age)
        print("Department:", department)
        print("Year of Study:", year)

    else:
        print("\nStudent is not eligible for admission.")

    choice = input("\nDo you want to add another student? (yes/no): ")

    if choice.lower() != "yes":
        break

# Display all registered student names
print("\n===== Registered Student Names =====")

for name in student_names:
    print(name)

# Display total students
print("\nTotal Students Registered:", len(students))
