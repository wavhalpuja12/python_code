
a,b = 0,1
num= int(input("how may fibbo digit you required:"))
for i in range(num+1):
    print(a, end=" ")
    c= a+b
    a=b
    b=c