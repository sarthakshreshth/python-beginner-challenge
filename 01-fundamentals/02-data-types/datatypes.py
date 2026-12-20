#2.1

name = "Sarthak"
roll = 183
cgpa = 8.5
is_student = True

print(type(name))
print(type(roll))
print(type(cgpa))
print(type(is_student))

result = bool(roll)

print(roll)
print(result)

#2.2

C= float(input("Enter Temperature in Celsius :"))

F = 9/5*C+32

print(f"Temperature in Fahrenheit: {F:.3f}")

#2.3

a = int(input("Enter the length of rectangle :" ))
b = int(input("Enter the breadth of rectangle :" ))

print("Area of rectangle is :" , a*b)
print("Perimeter of rectangle is: " , 2*(a+b))

#2.4

print(a==b)
print(a>=b)
print(a<=b)
print(a!=b)
print(a>b)
print(a<b)

a = 10
b = 3

print(a)
print(b)

print(a > 5 and b > 5)
print(a > 5 or b > 5)
print(not (a > b))