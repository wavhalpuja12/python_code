'''tuple aalows us to packing and unpacking them into differnt variable'''


# Packing values into a tuple
my_tuple = 10, 20, 30
print(my_tuple)  # Output: (10, 20, 30)

# Unpacking means extracting values from a tuple into separate variables.

a, b, c = my_tuple
print(a, b, c)  # Output: 10 20 30

# Double packing refers to packing tuples inside another tuple — essentially nesting.

inner1 = (1, 2)
inner2 = (3, 4)

outer = (inner1, inner2)
print(outer)  # Output: ((1, 2), (3, 4))


