student_grades = {}

# Add new student
name = input("Enter student name to add: ")
grade = input("Enter grade: ")
student_grades[name] = grade

# Update existing student
name = input("Enter student name to update: ")
if name in student_grades:
    grade = input("Enter new grade: ")
    student_grades[name] = grade

# Print all
for name, grade in student_grades.items():
    print(f"{name}: {grade}")
