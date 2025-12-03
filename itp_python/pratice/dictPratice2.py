# fruits = {
#     "Apple":200,
#     "Mango":600,
#     "Orange":100,
#     "Banana":50,
#     "Cherry":340
# }
# print(fruits)

# # iterate Dictionary
# for key,value in fruits.items():
#     print(f" fruit name : {key}  price : {value}")

# #  Addition of all fruits prices  
# sum = 0 
# for key,value in fruits.items():
#     sum += value
    
# print(sum)

# #  Ask user enter key and print correspond value of the key

# k = input("Enter any key:")
# for key,value in fruits.items():
#     if key == k:
#         print(f"{key}:- {value}")
#         break

# else:
#     print("key not found")   
    
    
#  print highest price fruit
# fruits = {
#     "Apple": 200,
#     "Mango": 600,
#     "Orange": 100,
#     "Banana": 50,
#     "Cherry": 340
# }


# max_value = max(fruits.values())
# print("Maximum value:", max_value)


# max = 0
# for key,value in fruits.items():
#     if(value>max):
#         max = value
#         k = key
# print(f"maximum price  is :-{k}:{max}")
   
   
students = [
    { "rno":1, "name":"Rohit","m1":34 ,"m2":78,"m3":99
     },
    { "rno":2, "name":"Atharav","m1":77 ,"m2":56,"m3":100
     },
    { "rno":3, "name":"Riya","m1":74 ,"m2":66,"m3":89
     },
    { "rno":4, "name":" Sagar","m1":63 ,"m2":92,"m3":43
     },
    { "rno":5, "name":" Yash","m1":52 ,"m2":49,"m3":91
     }
]

# for i in students:
#     for key,value in i.items():
#         print(f" {key} :- {value}")
#     print()

# **************print rollnumber number**************
    
# rollno = int(input("Enter the rollnumber: "))
# f = 0

# for i in students:
#     for key, value in i.items():
#         if rollno == value:
#             print(i)
#             f = 1
# if f == 0:
#     print("Roll number does not exist")



            # *** print total of each student marks******
          
for student in students:
    total = student["m1"] + student["m2"] + student["m3"]
    print(f" Roll No: {student['rno']} , Total Marks: {total}")