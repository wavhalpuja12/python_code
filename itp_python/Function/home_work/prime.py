# Prime Number
def prime_num(num):
    count = 0
    for i in range(2,num):
        if(n%i==0):
            count+=1
    if(count==0):
        print("number is prime")
    else:
        print("not prime number")
n = int(input("Enter number:"))
prime_num(n)