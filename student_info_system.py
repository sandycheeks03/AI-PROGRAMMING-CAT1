def save_to_file(students):
    """Writes the list of students to students.txt"""
    with open("students.txt", "w") as file:
        for student in students:
            file.write(f"Name: {student['name']}, ID: {student['student_id']}, Favorite AI Tool: {student['favorite_AI_tool']}\n")
    print("Data saved to students.txt successfully.")

students = []

while True:
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    favorite_AI_tool = input("Enter favorite AI tool: ")

    student = {
        "name": name,
        "student_id": student_id,
        "favorite_AI_tool": favorite_AI_tool
    }

    students.append(student)

    more = input("Add another student? (yes/no): ").lower()
    if more != "yes":
        print(f"\nTotal students: {len(students)}")

print("Student Details:")
for s in students:
    print(f"Name: {s['name']}, ID: {s['student_id']}, Favorite Tool: {s['favorite_AI_tool']}")

save_to_file(students)
# student_info_system.py
# Collects and stores student information

def save_to_file(students):
    """Writes the list of students to students.txt"""
    with open("students.txt", "w") as file:
        for student in students:
            file.write(f"Name: {student['name']}, ID: {student['student_id']}, Favorite AI Tool: {student['favorite_AI_tool']}\n")
    print("Data saved to students.txt successfully.")

students = []
while True:
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    favorite_AI_tool = input("Enter favorite AI tool: ")

    student = {
        "name": name,
        "student_id": student_id,
        "favorite_AI_tool": favorite_AI_tool
    }

    students.append(student)

    more = input("Add another student? (yes/no): ").lower()
    if more != "yes":
        break

print(f"\nTotal students: {len(students)}")
print("Student Details:")
for s in students:
    print(f"Name: {s['name']}, ID: {s['student_id']}, Favorite Tool: {s['favorite_AI_tool']}")

save_to_file(students)

