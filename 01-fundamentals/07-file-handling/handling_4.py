name = input("Enter name: ")
marks = input("Enter marks: ")

with open('student.txt', 'w') as file:
    file.write(name + '\n')

with open('student.txt', 'a') as file:
    file.write(marks)

try:
    with open('student.txt', 'r') as file:
        content = file.read()

        if content.strip() == '':
            print("File is empty!")
        else:
            print(content)

except FileNotFoundError:
    print("File does not exist!")