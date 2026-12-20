marks = []

for i in range(5):
    a = int(input("Enter marks: "))
    marks.append(a)

print(marks)

total = sum(marks)
average = total/len(marks)
highest = max(marks)
lowest = min(marks)

print(total)
print(average)
print(highest)
print(lowest)