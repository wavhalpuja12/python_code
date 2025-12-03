def outerfun():
    print("In outer function")
    
    def innerfun():
        print("in inner function")
        
    def innerfun1():
        print("innerfun1 function")
    return innerfun ,innerfun1

ret = outerfun()
for x in ret:
    x()
    
# In outer function
# in inner function
# innerfun1 function