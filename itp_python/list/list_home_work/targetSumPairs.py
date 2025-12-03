#Find All Pairs in a List That Sum Up to a Given Number

list1 =[2,4,5,6,7,8,3,9,1]
targe_sun = 10
pairs =[]

for i in range(len(list1)):
    for j in range(i+1,len(list1)):
        if (list1[i]+list1[j])==targe_sun:
            pairs.append((list1[i],list1[j]))
            
print(pairs)
            