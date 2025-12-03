# 1) Write a function to calculate area and perimeter of a rectangle

# def rectangle_area(x,y):
#     return x*y
    
# print(rectangle_area(2,3))

# def rectangle_perimeter(x,y):
#     return 2*x+2*y
    
# print(rectangle_perimeter(2,3))
    
    
# 2)Write a function to calculate area and circumference of a circle

# def circle(x):
#     print("area:", 3.14*x**2)
#     print("circumference:",2*3.14*x)
# circle(3)


# 3)Write a function to calculate power of a number raised to other. E.g.- ab.

# def power(a,b):
#     return a**b
# print(power(3,4))

    # 4)  Write a function to print prime factor of a number
# def primefactor(num):
#     for i in range(1,num+1):
#         if(num%i==0):
            
#             is_prime=True
#             for j in range(2,i//2+1):
#                 if(i%j==0):
#                     is_prime=False
#                     break
#             if is_prime:
#                 print(i)
                    
# num=int(input("Enter any number:"))
# primefactor(num)            
            
    #   5) Using recursion, write a function to know nth term of a Fibonacci series.   

# def solve(n):
#    if n <= 2:
#       return n - 1
#    else:
#       return solve(n - 1) + solve(n - 2)

# n = 8
# print(solve(n))


#   6) Write a function to tell user if he/she is able to vote or not.( Consider minimum age of voting to be 18. )

# def vote(num):
#     if(num>18):
#         print("she is able to vote")
#     else:
#         print("she is noy able to vote")
# num=int(input("Enter number of voter:"))
# vote(num)


            # 7)Print multiplication table of 12 using recursion
            
# def table(n,i):
#     if i>10:
#         return
#     print(n*i)
        
#     return table(n,i+1)
# n=8
# table(n,1) 


        #    9) Write a function “perfect()” that determines if parameter number is a
        # perfectnumber in the range of 1,1000. 
# def perfect(num):       
#     total=0  
     
#     for i in range(1,num):
#         if(num%i==0):
            
#             total+=i
            
#     if(total==num):
#         print(num)
# for num in range(1,1001):
#     perfect(num)





  
    



  
                #   10)Write a function to check if a number is even or not.
                
# def evenodd(num):
#     if(num%2==0):
#         print("number is even")
#     else:
#         print("number is odd")
# num=int(input("Enter any number:"))
# evenodd(num)




          # 11.Write a function to check if a number is prime or not
          
# def primenumber(num):
#     is_prime=True
#     for i in range(2,(num//2)+1):
#         if(num%i==0):
#             is_prime = False
#             print("number is not prime")
#             break
        
#     if is_prime:
#         print("number is prime")
            
# num=int(input("Enter any number:"))
# primenumber(num)




    #   **** how to call multiple function in 1 program******
    
# def AreaOfRectangle(length,bredth):

#     return length*breadth

# def PerimeterOfRectangle(length,breadth):

#     return 2*length + 2*breadth

# def AreaOfCircle(radius):
#     pi = 3.142

#     return pi*(radius*radius)

# def CircumferenceOfCircle(radius):
#      pi = 3.142
     
#      return 2*pi*radius 

# def PrimeFactor(num):
#     for i in range(1,num+1):
    
#         if num%i==0:
#             x = i

#             is_prime = True
#             for j in range(2,x//2+1):
#                 if x%j==0:
#                     is_prime =False
#                     break
#             if is_prime:
#                 print(x) 


# print("****Welcome****")

# while True:
#     print("Which Operation do you want to Perform?")
#     print("1)Find Area of Rectangle \n2)Perimeter of a Rectangle \n3)Area of Circle \n4)Circumeference of aCircle \n5)Prime Factor")

#     op = int(input("Enter Operation do you want to perform : "))

#     if op==1:
#         length = int(input("Enter Length: "))
#         breadth = int(input("Enter Breadth: "))
#         print("Area of Rectangle: ",AreaOfRectangle(length,breadth))
#     elif op==2:
#         length = int(input("Enter Length: "))
#         breadth = int(input("Enter Breadth: "))
#         print("Perimeter of Rectangle: ",PerimeterOfRectangle(length,breadth))
#     elif op==3:
#         radius = int(input("Enter Radius of Circle: "))
#         print("Area of Circle: ",AreaOfCircle(radius))
#     elif op==4:
#         radius = int(input("Enter Radius of Circle: "))
#         print("Circumference of Circle: ",CircumferenceOfCircle(radius))
#     elif op==5:
#         num = int(input("Enter a Number: "))
#         PrimeFactor(num)
#     else:
#         print("Enter a Valid Number")   