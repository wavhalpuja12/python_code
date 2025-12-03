class NegativeNumberError(Exception):
    pass
try:
    num = int(input("Enter the number:"))
    if(num>0):
        pass
    else:
        raise NegativeNumberError
    
except NegativeNumberError:
    print("Enter positive number")
    
finally:
    print("number validation done......")
    