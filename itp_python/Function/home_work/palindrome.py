# Palindrome Number 
def palindrome_num(num):
    result =0
    original= num
    while(num>0):
        rem =num%10
        result= result*10+rem
        num //=10
    if(result==original):
        print("number is palindrome ")
    else:
        print("number is not palindrome number")
palindrome_num(121)