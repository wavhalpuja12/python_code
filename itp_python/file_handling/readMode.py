# file = open("ddd.txt","r")
# print(file.read())

# Read File

file = open("ddd.txt","r")

print(file.read())
file.close()

file = open("ddd.txt","r")
print(file.read(10)) #o/p = hiii pune
file.close()

file = open("ddd.txt","r")
print(file.readline()) #o/p = This is File Handling and its a 1st Line.
file.close()

file = open("ddd.txt","r")
print(file.readlines()) #o/p = ['This is File Handling and its a 1st Line.\n', 'This is 2nd Line. \n', 'This is 3rd Line']
file.close()


