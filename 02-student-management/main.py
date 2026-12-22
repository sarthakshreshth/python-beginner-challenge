
students = []

try:
    with open("students.txt", "r") as file:
        lines = file.readlines()

    for line in lines:
        data = line.strip().split(",")

        student = {
            "name": data[0],
            "roll": int(data[1]),
            "marks": float(data[2])
        }

        students.append(student)

except FileNotFoundError:
    print("No previous student records found. Starting fresh!")

print("===== STUDENT MANAGEMENT SYSTEM =====")

while True:
    print("\n===== MENU =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 5:
        print("Exiting Student Management System...")
        break

    elif choice not in [1, 2, 3, 4, 5]:
        print("Enter Valid option")

    elif choice == 1:
        name = input("Enter student name: ")

        while True:
            try:
                roll = int(input("Enter student roll: "))
                break
            except ValueError:
                print("Roll number must be an integer! Try again.")

        exists = False

        for student in students:
            if roll == student["roll"]:
                exists = True
                break

        while exists:
            print("Same roll already exists!!")

            while True:
                try:
                    roll = int(input("Enter another student roll: "))
                    break
                except ValueError:
                    print("Roll number must be an integer! Try again.")

            exists = False

            for student in students:
                if roll == student["roll"]:
                    exists = True
                    break

        while True:
            try:
                marks = float(input("Enter student marks: "))
                break
            except ValueError:
                print("Marks must be a number! Try again.")

        student = {
            "name": name,
            "roll": roll,
            "marks": marks
        }

        students.append(student)
        print("Student added successfully!")

        with open("students.txt", "a") as file:
            file.write(
                student["name"] + "," +
                str(student["roll"]) + "," +
                str(student["marks"]) + "\n"
            )

    elif choice == 2:
        if not students:
            print("No students found!")
        else:
            for student in students:
                print("Name:", student["name"])
                print("Roll:", student["roll"])
                print("Marks:", student["marks"])

    elif choice == 3:
        found = False

        while True:
            try:
                search = int(input("Enter Student's roll no. to search: "))
                break
            except ValueError:
                print("Roll number must be an integer! Try again.")

        for student in students:
            if student["roll"] == search:
                print("Student Found!!")
                print("Name:", student["name"])
                print("Marks:", student["marks"])
                found = True

        if not found:
            print("Student not found!")

    elif choice == 4:
        if not students:
            print("No students found!")
        else:
            total = 0

            for student in students:
                total = total + student["marks"]

            average = total / len(students)
            print("Average:", average)
