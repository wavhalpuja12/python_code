# Find the Largest and Smallest Elements in a List

list1 = [2,4,5,67,89,4,6]
largest = list1[0]
smallest = list1[0]
for i in list1:
    if(i>largest):
        largest= i
    elif(i<smallest):
        smallest=i
print(smallest)       
print(largest)