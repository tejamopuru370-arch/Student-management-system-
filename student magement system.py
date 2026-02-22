import json
import os

FILE_NAME = "students_data.json"

class Student:
    """Encapsulates a single student's data."""
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }

    def from_dict(data):
        return Student(
            data["student_id"],
            data["name"],
            data["grade"]
        )

class StudentManager:
    """Encapsulates all operations like add, update, delete, and list."""
    def __init__(self):
        self.students = {}  
        self.load_data()

    def add_student(self, student_id, name, grade):
        if student_id in self.students:
            print("Error: Student ID already exists!")
            return

        self.students[student_id] = Student(student_id, name, grade)
        self.save_data()
        print(f" Student '{name}' added successfully!")

    def update_student(self, student_id, name=None, grade=None):
        if student_id not in self.students:
            print("Error: Student not found!")
            return

        student = self.students[student_id]
        if name:
            student.name = name
        if grade:
            student.grade = grade
            
        self.save_data()
        print(f"Student ID {student_id} updated successfully!")

    def delete_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            print(f"Student ID {student_id} deleted successfully!")
        else:
            print("Error: Student not found!")

    def list_students(self):
        if not self.students:
            print("No student records found in the system.")
            return

        print("\n" + "="*45)
        print(f"{'ID':<10} | {'Name':<20} | {'Grade':<5}")
        print("-" * 45)
        for s in self.students.values():
            print(f"{s.student_id:<10} | {s.name:<20} | {s.grade:<5}")
        print("="*45 + "\n")

    def save_data(self):
        """Persists records to a JSON file."""
        with open(FILE_NAME, "w") as f:
            json.dump({sid: s.to_dict() for sid, s in self.students.items()}, f, indent=4)

    def load_data(self):
        """Loads records from a JSON file on startup."""
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                data = json.load(f)
                for sid, s_data in data.items():
                    self.students[sid] = Student.from_dict(s_data)

def main():
    manager = StudentManager()

    while True:
        print("\n🎓 ====== Student Management System ======")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List All Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            s_id = input("Enter Student ID: ").strip()
            name = input("Enter Student Name: ").strip()
            grade = input("Enter Student Grade (e.g., A, B+, 95): ").strip()
            if s_id and name and grade:
                manager.add_student(s_id, name, grade)
            else:
                print("Error: All fields are required!")

        elif choice == "2":
            s_id = input("Enter Student ID to update: ").strip()
            print("Leave fields blank if you do not want to change them.")
            name = input("Enter new Name (or press Enter to skip): ").strip()
            grade = input("Enter new Grade (or press Enter to skip): ").strip()
            
            # Only pass values if the user actually typed something
            manager.update_student(
                s_id, 
                name=name if name else None, 
                grade=grade if grade else None
            )

        elif choice == "3":
            s_id = input("Enter Student ID to delete: ").strip()
            manager.delete_student(s_id)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Saving data and exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()