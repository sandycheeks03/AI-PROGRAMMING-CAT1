def save_to_file(students_list):
    """Save the list of students to a text file."""
    with open('students.txt', 'w') as file:
        file.write("=" * 50 + "\n")
        file.write("STUDENT INFORMATION SYSTEM\n")
        file.write("=" * 50 + "\n\n")
        file.write(f"Total number of students: {len(students_list)}\n\n")
        
        for i, student in enumerate(students_list, 1):
            file.write(f"Student {i}:\n")
            file.write(f"  Name: {student['name']}\n")
            file.write(f"  Student ID: {student['student_id']}\n")
            file.write(f"  Favorite AI Tool: {student['favorite_AI_tool']}\n")
            file.write("-" * 50 + "\n")
    
    print("\nData saved to students.txt successfully!")


def print_students(students_list):
    """Print all student details in a formatted manner."""
    print("\n" + "=" * 50)
    print("STUDENT INFORMATION SYSTEM")
    print("=" * 50)
    print(f"\nTotal number of students: {len(students_list)}\n")
    
    for i, student in enumerate(students_list, 1):
        print(f"Student {i}:")
        print(f"  Name: {student['name']}")
        print(f"  Student ID: {student['student_id']}")
        print(f"  Favorite AI Tool: {student['favorite_AI_tool']}")
        print("-" * 50)


def main():
    """Main function to run the student information system."""
    students = []
    
    print("Welcome to the Student Information System!")
    print("=" * 50)
    
    while True:
        print("\nEnter student details:")
        
        # Get student information
        name = input("Name: ").strip()
        student_id = input("Student ID: ").strip()
        favorite_AI_tool = input("Favorite AI Tool: ").strip()
        
        # Create student dictionary
        student = {
            'name': name,
            'student_id': student_id,
            'favorite_AI_tool': favorite_AI_tool
        }
        
        # Append to students list
        students.append(student)
        
        print(f"\nStudent '{name}' added successfully!")
        
        # As

