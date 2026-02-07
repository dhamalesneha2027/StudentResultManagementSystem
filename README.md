# Student Result Management System

## Project Title
**Student Result Management System**

## Problem Statement
Educational institutions need an efficient way to manage student records, including personal details and academic performance. Manual record-keeping is time-consuming and prone to errors. This project aims to automate the process of storing, retrieving, updating, and computing student results using a simple console-based application.

## Features
- **Add a new student**: Input student details and marks.
- **View all students**: distinct display of all student records.
- **Search student**: Find specific student details using their unique Roll Number.
- **Update student marks**: Modify marks for an existing student and auto-recalculate grades.
- **Delete student record**: Remove a student's data permanently.
- **Data Persistence**: All records are saved in `students.json`, ensuring data is not lost after the program exits.
- **Auto-calculation**: Automatically computes Total Marks, Percentage, and Grade based on input.

## Technologies Used
- **Language**: Python 3.x
- **Data Storage**: JSON (File Handling)
- **Interface**: Command Line Interface (CLI)

## Directory Structure
```
StudentResultManagementSystem/
│
├── main.py          # Main application script
├── students.json    # Data storage file (auto-created)
└── README.md        # Project documentation
```

## Steps to Run the Program

1.  **Prerequisites**: Ensure you have Python installed on your system. You can verify this by running:
    ```bash
    python --version
    ```

2.  **Navigate to the project directory**:
    Open your terminal or command prompt and move to the folder containing `main.py`.
    ```bash
    cd "path/to/StudentResultManagementSystem"
    ```

3.  **Run the application**:
    Execute the following command:
    ```bash
    python main.py
    ```

4.  **Interact with the menu**:
    Follow the on-screen prompts to manage student records.

## Sample Menu Output
```text
--- Student Result Management System ---
1. Add Student
2. View All Students
3. Search Student
4. Update Student Marks
5. Delete Student
6. Exit
Enter your choice (1-6): 
```

## Grade Criteria
- **A**: 90% and above
- **B**: 75% - 89%
- **C**: 60% - 74%
- **D**: 50% - 59%
- **Fail**: Below 50%
