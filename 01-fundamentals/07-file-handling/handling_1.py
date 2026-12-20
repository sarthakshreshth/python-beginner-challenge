with open('mydata.txt', 'w') as file:
    file.write('Sarthak CSE')

with open('mydata.txt', 'r') as file:
    content = file.read()
    print(content)