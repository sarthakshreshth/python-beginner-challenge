

Year = int(input("Enter a Year :"))

if Year%400 == 0 or (Year%4 == 0 and Year%100!=0):
    print("Leap year")
else:
    print("Not a leap year")
