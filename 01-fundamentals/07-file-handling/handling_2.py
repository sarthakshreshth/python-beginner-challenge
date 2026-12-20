name = input("Enter name: ")
marks = input("Enter marks: ")

with open('student.txt', 'w') as file:
    file.write(name + '\n')

with open('student.txt', 'a') as file:
    file.write(marks)


with open('student.txt', 'r') as file:
    content = file.read()
    print(content)