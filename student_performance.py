
students = []


def get_integer(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Wrong Input! Please enter an integer.")


def add_student():
    total = get_integer("\nEnter number of students: ")

    while total <= 0:
        print("Number of students must be greater than 0!")
        total = get_integer("Enter number of students: ")

    for i in range(total):
        print("\nEnter Student Details")

        while True:
            roll = get_integer("Enter Roll Number: ")

            if roll <= 0:
                print("Roll Number must be positive!")
                continue

            duplicate = False

            for s in students:
                if s[0] == roll:
                    duplicate = True
                    break

            if duplicate:
                print("Roll Number already exists! Try again.")
            else:
                break

        while True:
            name = input("Enter Name: ")

            if name.strip() == "":
                print("Wrong Input! Name cannot be empty.")

            elif not name.replace(" ", "").isalpha():
                print("Wrong Input! Please enter a valid name.")

            else:
                break

        marks = get_integer("Enter Marks (out of 100): ")

        while marks < 0 or marks > 100:
            print("Wrong Input! Marks must be between 0 and 100.")
            marks = get_integer("Enter Marks (out of 100): ")

        students.append([roll, name, marks])

    print("\nStudent details added successfully!")


def display_students():
    if len(students) == 0:
        print("\nNo student records found!")
        return

    print("\n----- STUDENT DETAILS -----")
    print("Roll No\tName\tMarks")

    for s in students:
        print(s[0], "\t", s[1], "\t", str(s[2]) + "/100")


def sort_students():
    if len(students) == 0:
        print("\nNo records available!")
        return

    students.sort(key=lambda x: x[2], reverse=True)

    print("\n----- STUDENT RANKING -----")
    print("Rank\tRoll No\tName\tMarks")

    for i, s in enumerate(students, start=1):
        print(i, "\t", s[0], "\t", s[1], "\t", str(s[2]) + "/100")


def search_student():
    if len(students) == 0:
        print("\nNo student records found!")
        return

    search_roll = get_integer("\nEnter Roll Number to search: ")

    for s in students:
        if s[0] == search_roll:
            print("\nStudent Found!")
            print("Roll Number:", s[0])
            print("Name:", s[1])
            print("Marks:", str(s[2]) + "/100")
            return

    print("\nStudent not found!")


while True:

    print("\n==============================")
    print(" STUDENT PERFORMANCE SYSTEM")
    print("==============================")

    print("1. Add Student")
    print("2. Display Students")
    print("3. Show Student Ranking")
    print("4. Search Student")
    print("5. Exit")

    choice = get_integer("\nEnter your choice: ")

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        sort_students()

    elif choice == 4:
        search_student()

    elif choice == 5:
        print("\nThank you for using the system!")
        break

    else:
        print("\nInvalid choice! Try again.")