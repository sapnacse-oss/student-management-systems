import csv
import os

FILE_NAME = "students.csv"
FIELDS = ["ID", "Name", "Semester", "Department"]


def read_students():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", newline="") as file:
        return list(csv.DictReader(file))


def save_students(students):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    if any(s["ID"] == sid for s in students):
        print("Student ID already exists!")
        return
    name = input("Enter Name: ")
    sem = input("Enter Semester: ")
    dept = input("Enter Department: ")
    students.append({"ID": sid, "Name": name, "Semester": sem, "Department": dept})
    save_students(students)
    print("Student added successfully!")


def display_students():
    students = read_students()
    if not students:
        print("No student records found!")
        return
    for s in students:
        print(s)


def search_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == sid:
            print("Student Found!")
            print(s)
            return
    print("Student not found!")


def update_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == sid:
            s["Name"] = input("Enter New Name: ")
            s["Semester"] = input("Enter New Semester: ")
            s["Department"] = input("Enter New Department: ")
            save_students(students)
            print("Student updated successfully!")
            return
    print("Student not found!")


def delete_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    updated = [s for s in students if s["ID"] != sid]
    if len(updated) == len(students):
        print("Student not found!")
        return
    save_students(updated)
    print("Student deleted successfully!")


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
    