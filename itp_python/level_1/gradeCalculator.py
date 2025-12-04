'''
7.	Grade Calculator
Take marks as input and assign grades:
o	90 and above → A
o	75–89 → B
o	60–74 → C
o	40–59 → D
o	Below 40 → Fail
'''
marks = int(input("Enter marks:"))

if(marks>=90):
    print("student pass with A grade")
elif(marks>=75):
    print("student pass with B grade")
elif(marks>=60):
    print("student pass with C grade")

elif(marks>=40):
    print("student pass with D grade")
    
else:
    print("Student Fail")