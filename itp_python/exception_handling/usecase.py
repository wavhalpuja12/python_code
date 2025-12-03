num1 = int(input("Enter number:"))
num2 = int(input("Enter number:"))
try:
    result = num1/num2
    print("operation result is:",result)
    
except ZeroDivisionError as e:
    print("Enter valid Denominator:",e)
    
except Exception:
    print("Something went wrong..")
    
finally:
    print("This is finall block  getting executed")