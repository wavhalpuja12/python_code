#  for updating tupple we convert tuple to list and list to tuple 

tuple_new = (101,"Welcome User",True,2)
list_new = list(tuple_new)
list_new.append("Pune")
# print(list_new)

print(tuple(list_new))