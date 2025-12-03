# greatest of three number..........with argument with return

# def greatnum(a,b,c):
#     if((a>b)and(a>c)):
#         return a
#     elif((b>a)and(b>c)):
#         return b
#     else:
#         return c

# num1 = int(input("Enter num1:"))
# num2 = int(input("Enter num2:"))
# num3 = int(input("Enter num3:"))
# print(greatnum(num1,num2,num3))


# print max number from given list using function (with argument no return)

# li = [2, 4, 56, 78, 99]
# def maxNumber(list1):
#     max1 = list1[0]   
#     for i in list1:   
#         if i > max1:
#             max1 = i
#     print(f" max number is:{max1}")

# maxNumber(li)

# print square and cube of numbers up to given range. square of even number  and odd = cube
# no retutn no argument

def squarecube():
    num = int(input("Enter  start of range:"))
    num1 = int(input("Enter  end of range:"))
    for i in range(num,num1+1):
        if(i%2==0):
            print(f"square of num {i}=:{i*i}")
        else:
            print(f"cube of num {i}=:{i**3}")
    

squarecube()
