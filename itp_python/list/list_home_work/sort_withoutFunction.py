#Sort a List Without Using the sort() Method

list1 =[2,4,5,6,7,2,3,4]
list2 =[]
for i in list1:
    if i not in list2:
        list2.append(i)
print(list2)