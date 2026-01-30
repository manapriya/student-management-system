import os

FILE_NAME = "students.txt"

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{roll},{name},{marks}\n")

    print(" Student added successfully!")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as f:
        print("\nRoll\tName\tMarks")
        print("----------------------")
        for line in f:
            roll, name, marks = line.strip().split(",")
            print(f"{roll}\t{name}\t{marks}")

def search_student():
    roll_no = input("Enter Roll No to search: ")
    found = False

    with open(FILE_NAME, "r") as f:
        for line in f:
            roll, name, marks = line.strip().split(",")
            if roll == roll_no:
                print("\nStudent Found:")
                print(f"Roll: {roll}")
                print(f"Name: {name}")
                print(f"Marks: {marks}")
                found = True
                break

    if not found:
        print(" Student not found.")

def delete_student():
    roll_no = input("Enter Roll No to delete: ")
    lines = []

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        found = False
        for line in lines:
            roll, name, marks = line.strip().split(",")
            if roll != roll_no:
                f.write(line)
            else:
                found = True

    if found:
        print("🗑 Student deleted successfully!")
    else:
        print(" Student not found.")

def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print(" Exiting program...")
            break
        else:
            print("Invalid choice!")

menu()
