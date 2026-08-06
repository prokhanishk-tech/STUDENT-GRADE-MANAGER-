import json
import os

# --- Configuration ---
DATA_FILE = 'students.json'
SUBJECTS = ['Math', 'English', 'Science', 'History', 'Computer Science']

# --- File Handling Functions ---
def load_data():
    """Loads student records from a JSON file."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                return json.load(file)
        except json.JSONDecodeError:
            return {} # Return empty dict if file is corrupted/empty
    return {}

def save_data(data):
    """Saves student records to a JSON file."""
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)
    print("\n[Success] Data saved to students.json!")

# --- Helper Functions ---
def calculate_average(grades):
    """Calculates the average of a dictionary of grades."""
    if not grades:
        return 0.0
    total = sum(grades.values())
    return total / len(grades)

def get_letter_grade(average):
    """Returns the letter grade based on the average."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

# --- Main Feature Functions ---
def add_student(data):
    print("\n--- Add New Student ---")
    student_id = input("Enter Student ID: ").strip()
    
    if student_id in data:
        print("[Error] Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()
    grades = {}
    
    print("\nEnter grades (0-100) for the following subjects:")
    for subject in SUBJECTS:
        while True:
            try:
                grade = float(input(f"{subject}: "))
                if 0 <= grade <= 100:
                    grades[subject] = grade
                    break
                else:
                    print("[Error] Grade must be between 0 and 100.")
            except ValueError:
                print("[Error] Please enter a valid number.")

    data[student_id] = {
        'name': name,
        'grades': grades
    }
    print(f"\n[Success] Student '{name}' added successfully!")

def view_student(data):
    print("\n--- View Student ---")
    student_id = input("Enter Student ID to search: ").strip()
    
    if student_id in data:
        student = data[student_id]
        avg = calculate_average(student['grades'])
        letter = get_letter_grade(avg)
        
        print(f"\nRecord for ID: {student_id}")
        print(f"Name: {student['name']}")
        print("-" * 20)
        for subject, grade in student['grades'].items():
            print(f"{subject}: {grade}")
        print("-" * 20)
        print(f"Average: {avg:.2f}")
        print(f"Letter Grade: {letter}")
    else:
        print("[Error] Student not found.")

def update_grades(data):
    print("\n--- Update Grades ---")
    student_id = input("Enter Student ID: ").strip()
    
    if student_id in data:
        student = data[student_id]
        print(f"\nUpdating grades for {student['name']}.")
        
        for subject in SUBJECTS:
            current_grade = student['grades'].get(subject, 0)
            update = input(f"{subject} (Current: {current_grade}) - Enter new grade or press Enter to skip: ").strip()
            
            if update:
                try:
                    new_grade = float(update)
                    if 0 <= new_grade <= 100:
                        student['grades'][subject] = new_grade
                    else:
                        print("[Error] Grade must be between 0 and 100. Skipping.")
                except ValueError:
                    print("[Error] Invalid number. Skipping.")
        print("\n[Success] Grades updated!")
    else:
        print("[Error] Student not found.")

def delete_student(data):
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ").strip()
    
    if student_id in data:
        name = data[student_id]['name']
        del data[student_id]
        print(f"\n[Success] Student '{name}' (ID: {student_id}) has been removed.")
    else:
        print("[Error] Student not found.")

def show_all_students(data):
    print("\n--- All Students ---")
    if not data:
        print("No students in the system.")
        return
        
    print(f"{'ID':<10} | {'Name':<20} | {'Average':<10} | {'Grade'}")
    print("-" * 55)
    for student_id, info in data.items():
        avg = calculate_average(info['grades'])
        letter = get_letter_grade(avg)
        print(f"{student_id:<10} | {info['name']:<20} | {avg:<10.2f} | {letter}")

def class_statistics(data):
    print("\n--- Class Statistics ---")
    if not data:
        print("Not enough data to calculate statistics.")
        return
        
    total_students = len(data)
    averages = [calculate_average(info['grades']) for info in data.values()]
    
    overall_average = sum(averages) / total_students
    highest_average = max(averages)
    lowest_average = min(averages)
    
    print(f"Total Number of Students: {total_students}")
    print(f"Overall Class Average:    {overall_average:.2f}")
    print(f"Highest Average:          {highest_average:.2f}")
    print(f"Lowest Average:           {lowest_average:.2f}")

# --- Main Program Loop ---
def main():
    data = load_data()
    
    while True:
        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. View Student")
        print("3. Update Grades")
        print("4. Delete Student")
        print("5. Show All Students")
        print("6. Class Statistics")
        print("7. Save Data")
        print("8. Exit")
        print("=================================")
        
        choice = input("Select an option (1-8): ").strip()
        
        if choice == '1':
            add_student(data)
        elif choice == '2':
            view_student(data)
        elif choice == '3':
            update_grades(data)
        elif choice == '4':
            delete_student(data)
        elif choice == '5':
            show_all_students(data)
        elif choice == '6':
            class_statistics(data)
        elif choice == '7':
            save_data(data)
        elif choice == '8':
            # Option to save before exiting
            save_first = input("Would you like to save before exiting? (y/n): ").strip().lower()
            if save_first == 'y':
                save_data(data)
            print("Exiting program. Goodbye!")
            break
        else:
            print("[Error] Invalid choice. Please select a number from 1 to 8.")

if __name__ == "__main__":
    main()