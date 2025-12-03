# Print Even Numbers between 1-50 
def even_num(num):
    for i in range(1,num+1):
        if(i%2==0):
            print(i,end=" ")
    
even_num(50)