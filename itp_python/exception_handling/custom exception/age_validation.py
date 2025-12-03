
class UnderAgeError(Exception):
    pass
try:
    age = int(input("Enter the age:"))
    if(age>=18):
        print("eligible for votting")
        
    else:
        
        raise UnderAgeError
        
except UnderAgeError:
    print(" above 18 are eligible for votting")
        
finally:
     print(" Thank you for participation.......")
        
    