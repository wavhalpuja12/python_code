#Rotate a List by n Positions

list1 = [3,5,7,5,3]
n=2

list1[:n]=list1[n:]
print(list1)