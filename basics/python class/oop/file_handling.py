# +

# f=open("handling.txt","r")
# print(f.read())



# f=open("handling.txt","w")
# f.write("oddjbgcvdsgvd")


# f=open("handling.txt","a")
# f.write("hiiiiiiiiiiiiiiiiiiiii")




# f = open("handling.txt", "w")
# f.write("Woops! I have deleted the content!")
# f.close()




# import os
# if os.path.exists("handling.txt"):
#   os.remove("handling.txt")
# else:
#   print("The file does not exist")




file=input("Enter file name:")
while True:
    print("Welcome")
    
    print("1)create file")
    print("2)read file")
    print("3)write file")
    print("4)append file")
    op=int(input("Enter operation do you want to perform?"))
    if op==1:
        f=open(file,"x")
        
        f.close()
    elif op==2:
        f=open(file,"r")
        print(f.read())
        f.close()
    elif op==3:
        f=open(file,"w")
        f.write("welcome to pune")
        f.close()
    
    elif op==4:
        f=open(file,"a")
        txt=input("Enter text to write in file")
        f.write(f"{txt}")
        f.close()
    


