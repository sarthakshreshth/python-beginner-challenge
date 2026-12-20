a = float(input('Enter first number: '))
b = float(input('Enter second number: '))

op = input('Enter operator (+, -, *, /): ')

if op == '+':
    print(a+b)
elif op == '-':
    print(a-b)
elif op == '*':
    print(a*b)
elif op == '/':
    if b != 0 :
        print(a/b)
    else:
        print("Division by zero not possible")
else:
    print("Invalid Operator")