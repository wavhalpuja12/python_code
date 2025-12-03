# flatten list

nested_list = [[1, 2], [3, 4], [5, 6]]
flat_list = []

for sublist in nested_list:
    for j in sublist:
        flat_list.append(j)

print("Flattened List:", flat_list)
