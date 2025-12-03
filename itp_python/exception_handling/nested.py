# a = 0
# b = 0
# try:
#     try:
        
#         num1 = int(input("Enter number:"))
#         num2 = int(input("Enter number:"))
#         result = num1/num2
#         print("operation result is:",result)
    
#     except :
#         print("Something went wrong..",)
    
#     finally:
#         print("This is  inner -finall block  getting executed")
    
# except ZeroDivisionError as e:
#     print("Enter valid Denominator:",e)
    

    
# finally:
#     print("This is finall block  getting executed")


try:
    
    try:
        a=int(input("Enter Value for A="))
        b=int(input("Enter Value for B="))
        result = a/b
        print("Result of Division=",result)

    except ValueError as ve:
        print("Enter Int Value only",ve)
    finally:
        print("Inner-Finally Block is Running..!")
except ZeroDivisionError as e :
    print("Enter Valid Denominator.",e)

finally :
    print("Outer-Finally Block is Running..!")