# Armstrong number

def armStrong(num):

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
    
armStrong(153)
    