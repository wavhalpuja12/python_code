# fibonacci series

def fibiSeries(num):
    a,b = 0,1
    for i in range(num+1):
        print(a, end=" ")
        c= a+b
        a=b
        b=c
    
fibiSeries(10)