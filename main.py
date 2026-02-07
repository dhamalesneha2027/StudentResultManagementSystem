import json
import os

# File to store student data
DATA_FILE = "students.json"

def load_data():
    """Loads student data from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_data(students):
    """Saves student data to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(students, f, indent=4)
    except IOError as e:
        print(f"Error saving data: {e}")

def calculate_grade(percentage):
    """Calculates grade based on percentage."""
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

def calculate_results(marks):
    """Calculates total, percentage, and grade from marks."""
    total_marks = sum(marks)
    percentage = total_marks / 5
    grade = calculate_grade(percentage)
    return total_marks, percentage, grade

def add_student(students):
    """Adds a new student record."""
    print("\n--- Add New Student ---")
    try:
        name = input("Enter Name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return

        roll_number = input("Enter Roll Number: ").strip()
        if not roll_number:
            print("Roll number cannot be empty.")
            return

        # Check for duplicate roll number
        for student in students:
            if student["roll_number"] == roll_number:
                print("Error: Student with this Roll Number already exists.")
                return

        marks = []
        print("Enter marks for 5 subjects (0-100):")
        for i in range(1, 6):
            while True:
                try:
                    mark = float(input(f"Subject {i}: "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

        total, percentage, grade = calculate_results(marks)

        student = {
            "name": name,
            "roll_number": roll_number,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade
        }
        students.append(student)
        save_data(students)
        print("Student added successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")

def view_students(students):
    """Displays all student records."""
    print("\n--- All Students ---")
    if not students:
        print("No records found.")
        return

    print(f"{'Roll No':<10} {'Name':<20} {'Total':<10} {'Percent':<10} {'Grade':<5}")
    print("-" * 60)
    for student in students:
        print(f"{student['roll_number']:<10} {student['name']:<20} {student['total']:<10} {student['percentage']:<10.2f} {student['grade']:<5}")

def search_student(students):
    """Searches for a student by roll number."""
    print("\n--- Search Student ---")
    roll_number = input("Enter Roll Number to search: ").strip()
    
    found = False
    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found:")
            print(f"Name: {student['name']}")
            print(f"Roll Number: {student['roll_number']}")
            print(f"Marks: {student['marks']}")
            print(f"Total: {student['total']}")
            print(f"Percentage: {student['percentage']:.2f}")
            print(f"Grade: {student['grade']}")
            found = True
            break
    
    if not found:
        print("Student not found.")

def update_student(students):
    """Updates marks for a student."""
    print("\n--- Update Student Marks ---")
    roll_number = input("Enter Roll Number to update: ").strip()
    
    student_index = -1
    for i, student in enumerate(students):
        if student["roll_number"] == roll_number:
            student_index = i
            break
    
    if student_index == -1:
        print("Student not found.")
        return

    print(f"Updating marks for {students[student_index]['name']}")
    marks = []
    print("Enter new marks for 5 subjects (0-100):")
    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Subject {i}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    total, percentage, grade = calculate_results(marks)
    
    students[student_index]["marks"] = marks
    students[student_index]["total"] = total
    students[student_index]["percentage"] = percentage
    students[student_index]["grade"] = grade
    
    save_data(students)
    print("Student marks updated successfully!")

def delete_student(students):
    """Deletes a student record."""
    print("\n--- Delete Student ---")
    roll_number = input("Enter Roll Number to delete: ").strip()
    
    initial_count = len(students)
    students[:] = [s for s in students if s["roll_number"] != roll_number]
    
    if len(students) < initial_count:
        save_data(students)
        print("Student record deleted successfully!")
    else:
        print("Student not found.")

def main():
    """Main function to run the application."""
    students = load_data()
    
    while True:
        print("\n--- Student Result Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_student(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
