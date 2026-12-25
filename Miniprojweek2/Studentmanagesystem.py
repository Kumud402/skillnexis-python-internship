students = {}

def load_students():
    try:
        file = open("students.csv", "r")
        for line in file:
            parts = line.strip().split(",")
            roll = parts[0]
            name = parts[1]
            marks = parts[2]
            students[roll] = [name, marks]
        file.close()
    except FileNotFoundError:
        print("No file yet. Starting new.")

def save_students():
    file = open("students.csv", "w")
    for roll in students:
        name = students[roll][0]
        marks = students[roll][1]
        file.write(roll + "," + name + "," + marks + "\n")
    file.close()

def add_student():
    roll = input("Enter roll number: ")
    if roll in students:
        print("Roll number already exists")
    else:
        name = input("Enter name: ")
        marks = input("Enter marks: ")
        students[roll] = [name, marks]
        save_students()
        print("Student added")

def search_student():
    roll = input("Enter roll number to search: ")
    if roll in students:
        print("Name:", students[roll][0])
        print("Marks:", students[roll][1])
    else:
        print("Student not found")

def delete_student():
    roll = input("Enter roll number to delete: ")
    if roll in students:
        del students[roll]
        save_students()
        print("Student deleted")
    else:
        print("Student not found")

def show_students():
    if len(students) == 0:
        print("No students yet")
    for roll in students:
        print("Roll:", roll, "| Name:", students[roll][0], "| Marks:", students[roll][1])

load_students()

while True:
    print("\n1. Add student")
    print("2. Search student")
    print("3. Delete student")
    print("4. Show all students")
    print("5. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        search_student()
    elif choice == 3:
        delete_student()
    elif choice == 4:
        show_students()
    elif choice == 5:
        print("Bye")
        break
    else:
        print("Invalid choice")