#Find the Intersection of Two Lists
l1 = [2,4,5,6,4]
l2 = [2,5,4,6,7,8,4]
intersection= []

for i in l1:
    if i in l2:
        intersection.append(i)
print(intersection)
    
 