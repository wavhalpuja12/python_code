class InvalidMarksError(Exception):
    pass
try:
    marks = int(input("Enter marks:"))
    if(marks >0 and marks <=100):
        print("marks are valid")
    else:
        raise InvalidMarksError
    
except InvalidMarksError:
    print("Enter valid range")
    
finally:
    print("Marks validation done.......")