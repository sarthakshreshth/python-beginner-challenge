while 1:
    try:
        marks = int(input("Enter marks :"))
        break
    except ValueError:
        print("Invalid Input")


print(marks)