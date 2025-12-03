num1 = int(input("Enter num1:"))
num2 = int(input("Enter num2:"))
try:
   
    result = num1/num2
    print("result",result)
    
except ZeroDivisionError as e:   
    print("Enter valid number......",e)
except ValueError:
    print("Enter the value.....")
except:
    print("Something went wrong......")
    
    
   # '''To prevent program crashes
#✔ To handle unexpected inputs
#✔ To show user-friendly messages
#✔ To continue program execution safely

#