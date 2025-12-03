def fibbo(num1,num2,n,sum):
    if(n>sum):
        print(sum,end=" ")
        num1 = num2
        num2 = sum
        sum = num1+num2
        fibbo(num1,num2,n,sum)
n=10       
num1 = 0
num2 = 1
print(num1,num2,end=" ")
sum = num1+num2
fibbo(num1,num2,n,sum)