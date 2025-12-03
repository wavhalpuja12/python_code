class OddNumberError(Exception):
    pass
try:
    num = int(input("Enter the number:"))
    if(num%2==0):
        print("number is even", num)
    else:
        raise OddNumberError
except OddNumberError as e:
    print("Even number are allowed",e)
    
finally:
    print("number validation are done....")