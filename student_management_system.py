
students = []

def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts=line.split(",")
                if len(parts) != 4:
                    print(f"Skipping invalid line: {line}")
                    continue
                student_id, name, marks,grade = line.strip().split(",")

                students.append({
                    "id": int(student_id),
                    "name": name,
                    "marks": float(marks),
                    "grade": grade,
                })

    except FileNotFoundError:
        pass

def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(
                f'{student["id"]},'
                f'{student["name"]},'
                f'{student["marks"]},'
                f'{student["grade"]}\n'
            )


def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        for student in students:
            if student["id"] == student_id:
                print("Student ID already exists!")
                return
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        # Automatically calculate grade
        grade = get_grade(marks)

        print("Student Grade:", grade)

        students.append({
            "id": student_id,
            "name": name,
            "marks": marks,
            "grade": grade
        })

        save_students()
        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numeric values.")

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

def display_students():
    if not students:
        print("No students available.")
        return

    for student in students:
        print(student)

def search_student():
    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:
            if student["id"] == student_id:
                print("Student Found:", student)
                return

        print("Student not found.")

    except ValueError:
        print("Enter a valid ID.")

def update_student():
    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:
            if student["id"] == student_id:
                name = input("Enter New Name: ")
                id=int(input("Enter New ID: "))
                marks = float(input("Enter New Marks: "))
                grade = input("Enter New Grade: ")

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return

                student["name"] = name
                student["id"] = id
                student["marks"] = marks
                student["grade"] = grade
                save_students()
                print("Student updated!")
                return

        print("Student not found.")

    except ValueError:
        print("Invalid input!")

def delete_student():
    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:
            if student["id"] == student_id:
                students.remove(student)
                save_students()
                print("Student deleted!")
                return

        print("Student not found.")

    except ValueError:
        print("Enter a valid ID.")

def average_marks():
    if not students:
        print("No student records available.")
        return

    average = sum(s["marks"] for s in students) / len(students)
    print("Average Marks:", average)
    

def calculate_grade():
    if not students:
        print("No student records available.")
        return

    for student in students:
        marks = student["marks"]
        if marks >= 90:
            grade = "A"
        elif marks >= 80:
            grade = "B"
        elif marks >= 70:
            grade = "C"
        elif marks >= 60:
            grade = "D"
        else:
            grade = "F"
        print(f"Student: {student['name']}, Grade: {grade}")
        # Find student with highest marks
def highest_marks():
    if not students:
        print("No student records found.")
        return

    highest = max(students, key=lambda s: s["marks"])

    print("\n--- Student with Highest Marks ---")
    print("Student ID:", highest["id"])
    print("Student Name:", highest["name"])
    print("Marks:", highest["marks"])


# Find student with lowest marks
def lowest_marks():
    if not students:
        print("No student records found.")
        return

    lowest = min(students, key=lambda s: s["marks"])

    print("\n--- Student with Lowest Marks ---")
    print("Student ID:", lowest["id"])
    print("Student Name:", lowest["name"])
    print("Marks:", lowest["marks"])

def count_students():
    print("Total number of students:", len(students))

load_students()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Average Marks")
    print("7. Calculate Grade")
    print("8. Highest Marks")
    print("9. Lowest Marks")
    print("10. Count Students")
    print("11. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_student()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            average_marks()
            

        elif choice == 7:
            calculate_grade()

        elif choice == 8:
            highest_marks()

        elif choice == 9:
            lowest_marks()
            

        elif choice == 10:
            count_students()

        elif choice == 11:
            save_students()
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a number from 1 to 11.")