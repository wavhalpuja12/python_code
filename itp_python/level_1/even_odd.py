# 1.	Even-Odd Checker
# Write a program that takes a number as input and checks whether it is even or odd.

num = int(input("Enter the number:"))

if(num % 2 == 0):
    print(num, "is even")
    
else:
    print(num,"is odd")