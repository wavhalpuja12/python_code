''' mutable,ordered, duplicate'''

# syntax: 
# list_name = [element1,element2,element3...etc]
info_list = [10,10.2,"Shreya",True,"Pune"]
# print(info_list)

player_names = ['Sachin','Virat','Rohit','Hardik','MSD']
# print(player_names)

# list constructor 
_user_id = list((101,102,103))
# print(_user_id)

# nested List 
reg_num = [ 101,[101,102,103],[104,105,106] ]
# print(reg_num)

# list() with string value 
u_name = list("John Doe")
# print(u_name)

# index in List 
# positive index and negative index 
player_names = ['Sachin','Virat','Rohit','Hardik','MSD']
# print(player_names[0])
# print(player_names[3])
# print(player_names[-1])
# print(player_names[-5])
# print(player_names[4])
# print(player_names[14])

# List slicing 
# syntax : listr[start : stop : step]
num_list = [0,1,2,3,4,5,6,7,8,9]
# print(num_list[1:5])
# print(num_list[2:8:2]) => [2,3,4,5,6,7] => [2,4,6]
# print(num_list[4:])
# print(num_list[:5])
# print(num_list[::3])
# print(num_list[::-1])

# new_list = [101,102,103,104,101]
# new_list.append(105)
# new_list.extend([106,107])
# new_list.insert(2,107)  # => syntax .insert(index,value)
# new_list.insert(4,107)
# new_list.remove(104)
# new_list.pop(2).............index
# new_list.clear()
# new_list1 = [101,107,108,104,103]
# new_list2 = [101,107,108,104,103]
# all_list = new_list1 + new_list2


# print(new_list.count(101))
# print(new_list.count(102))
# new_list.sort()
# new_list.reverse()
# print(new_list.index(103))

pin_code = [41230]
# print(pin_code*4)

new_list = [101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101,101,102,103,104,101]
# print(106 in new_list )
# print(102 in new_list )
# print(len(new_list))
new_list1 = [[101,102],[103,104]]
total_list = new_list1.copy()
# print(total_list)

iterating_list = [x**2 for x in range(11)]
print(iterating_list)