num=int(input("Enter any three digit number:"))
num1=num//100
num2=num%100
num3=num2//10
num4=num%10

print("reverse number is:",num4*100+num3*10+num1)