#Remove Duplicates from a List

l1 = [2,4,66,4,5,4,4,4,6,5,4,2,2]
l2 =[]

for i in l1:
    if i not in l2:
        l2.append(i)
print(l2)    