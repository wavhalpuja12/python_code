# # update list items

# fruits = ["Apple","Banana","mango","Kiwi","orange"]
# fruits[2] = "cherry"
# print(fruits)

# # lenght of list

# print(f"fruits length is: {len(fruits)}")

# # print list item following two method
# # 1 print all fruits using list
# for i in fruits:
#     print(i)
    
    
# # 2 Another way to write all fruits without range
# for i in range(0,len(fruits)):
#     print(fruits[i])
    
# print all fruits length which greater than 6

# fruits = ["Apple", "Banana", "mango", "Kiwi", "orange"]
# for i in fruits:
#     if len(i) >= 5:
#         print(i)
        
# #  seperate odd even numbers from list
# numbers = [23,45,66,70,78,45,45,34,35]
# even_list = []
# odd_list = []
# for i in numbers:
#     if(i%2 == 0):
#         even_list.append(i)
        
#     else:
#         odd_list.append(i)
        
# print(f"even number list are:{even_list}")
# print(f"odd number list are:{odd_list}")

# print alternate number from list
# print(numbers[::2])

# # print maximum number from list
# numbers = [23,45,66,70,78,45,45,34,35]

# max = numbers[0]
# for i in numbers:
#     if(i>max):
#         max = i
# print(f"maximum number is :{max}")
   
   
# check kiwi is present or not   

fruits = ["Apple", "Banana", "mango", "Kiwi", "orange"]
fname = input("Enter fruit name:")
f = 0
for i in  range (len(fruits)):
    if fruits[i] == fname:
        print(f"kiwi is present at {i} location")
        f = 1
        break
    
if( f == 0):
    print(f"fruit is not present")
    