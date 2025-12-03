''' sorted list with predefined function'''

# list1= [2,3,4,5,6,2,3]
# sorted_list= list(set(list1))
# print(sorted_list)

''' sorted list without predefined function'''

list1= [2,3,4,5,6,2,3]
uni_list =[]
for i in list1:
    if i not in uni_list:
        uni_list.append(i)
print(uni_list)





