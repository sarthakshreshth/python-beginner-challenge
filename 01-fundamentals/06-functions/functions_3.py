def average(marks):
    total = sum(marks)
    avg = total / len(marks)
    return avg
marks = [80, 90, 75, 85, 70]

result = average(marks)

print(result)
