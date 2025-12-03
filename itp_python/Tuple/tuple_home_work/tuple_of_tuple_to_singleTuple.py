#Convert a Tuple of Tuples to a Single Tuple
tuple_of_tuples = ((1, 2), (3, 4), (5,))
flattened = ()
for t in tuple_of_tuples:
    flattened += t
print(flattened)  # Output: (1, 2, 3, 4, 5)

#'''terate Over a Tuple and Print Each Element '''
my_tuple = (10, 20, 30, 40)

for item in my_tuple:
    print(item)
    
#'''Create a Tuple Without Using Parentheses (Tuple Packing)'''
packed_tuple = 1, 2, 3, "hello"
print(packed_tuple)
print(type(packed_tuple))

