# num = int(input("Enter any five digit number:"))
# num1 = num//10000

# num2 = num%100
# num3=num2//10
# a=num1+num3
# print("sum of first and second last digit:",a)


      #display number digit grtear than  the 2 corresponding digit
num = int(input("Enter any four digit number:"))
num1=num//1000

print(num1+2)
num2=num%1000

num3=num2//100
print(num3+2)
num4=num%100
num4=num4//10
print(num4+2)
num5=num%10
print(num5+2)
print((num1+2)*1000+(num3+2)*100 +(num4+2)*10+(num5+2))