num=36
num2=60

for i in range(1,min(num,num2)):
    if(num%i==0 and num2%i==0):
        hcf=i
        
print("hcf of ",num ,"and",num2 ,"is",hcf)
        
        