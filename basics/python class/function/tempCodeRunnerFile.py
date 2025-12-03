def primenumber(num):
    is_prime=True
    for i in range(1,(num//2)+1):
        if(num%i==0):
            is_prime = False
            print("number is not prime")
            break
        
    if is_prime:
        print("number is prime")
            
num=int(input("Enter any number:"))
primenumber(num)