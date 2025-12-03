#1) # local scope

# def muFunction():
#     x=300
#     print(x)
# muFunction()


# 2)# function inside function

# def myFunction():
#     x=200
#     def minerFunction():
#         print(x)
#     minerFunction()
# myFunction()

# # 3)Global scope

# x=212
# def myFunction():
#     print(x)
    
# myFunction()
# print(x)
    
    
    
    
# # 4)naming variables

# x=234
# def myFunction():
#     x=567
#     print(x)
# myFunction()
# print(x)

# 5)Global keyward

# def myFunction():
#     global x
#     x=678
# myFunction()
# print(x)






import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)

print(type(arr))