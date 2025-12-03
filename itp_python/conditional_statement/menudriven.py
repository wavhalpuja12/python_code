
print("Select choice:")
print("1. Reverse number")
print("2. prime number")
print("3. Armstrong number")
print("4. palindrone number")

choice = int(input("Select choice:"))

if(choice==1):
    num = int(input("Enter number:"))
    result =0
    while(num>0):
        rem =num%10
        result= result*10+rem
        num //=10
    print(result)

elif(choice==2):
    n= int(input("Enter number:"))
    count=0
    for i in range(2,n):
        if(n%i==0):
            count +=1
            break
    if(count==0):
        print(n,"is a prime number")
    else:
        print("not prime")   
        
elif(choice==3):
    num= int(input("enter number:"))
    original = num
    result=0

    while(num>0):
        rem=num%10
        result+=rem**3
        num//=10
    if(result==original):
        print(original," Armstrong number")
    else:
        print(original,"not Armstrong number")
     
    
elif(choice==4):
    num = int(input("Enter number:"))
    result =0
    original=num
    while(num>0):
        rem =num%10
        result= result*10+rem
        num //=10
    
    
    if(result== original):
        print(original,"number is palindrome number")
    else:
        print(original,"not palindrome")
        
else:
    print("Invalid output")
    
    

    

    
