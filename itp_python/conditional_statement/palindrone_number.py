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
    
    
