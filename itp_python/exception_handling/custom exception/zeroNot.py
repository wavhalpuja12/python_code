class ZeroNotAllowedError(Exception):
    pass
try:
    num = int(input("Enter the number:"))
    if(num!=0):
        pass
    else:
        raise ZeroNotAllowedError
except ZeroNotAllowedError as e:
    print("your number is zero so not allowed",e)
    
finally:
    print("number validation are done....")