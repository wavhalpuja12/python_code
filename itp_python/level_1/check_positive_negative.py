# 2.	Positive, Negative, or Zero
# Write a program that asks the user to enter a number and checks whether it is positive, negative, or zero.

num = int(input('Enter the number:'))
if(num>0):
    print(num,": num is positive")
elif(num<0):
    print(num,": num is Negative")  
elif(num == 0):
    print(num,":num is Zero")  
else:
    print("Invalid input")