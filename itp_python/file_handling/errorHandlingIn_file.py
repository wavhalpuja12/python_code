# Read operation using try and except  
# try:
#     readMode = open("ddd.txt","r")
#     print("i'm reading this data by read() function.")
#     print(readMode.read())
#     readMode.close()
# except FileNotFoundError as fne:
#     print("The file datas.txt is not Found",fne)

# finally:
#     print("file handling done.......")
    
try:
    readMode = open("ddd.txt","r")
    print("i'm reading this data by read() function.")
    print(readMode.readline(6))
    readMode.close()
except FileNotFoundError as fne:
    print("The file datas.txt is not Found",fne)

finally:
    print("file handling done.......")
    
    
try:
    readMode = open("ddd.txt","r")
    print("i'm reading this data by read() function.")
    print(readMode.readlines(6))
    readMode.close()
except FileNotFoundError as fne:
    print("The file datas.txt is not Found",fne)

finally:
    print("file handling done.......")