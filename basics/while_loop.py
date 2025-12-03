'''i=1
while (i<=10):
    print("Hellow World")     #print 10 times hellow world
    i=i+1'''
    
    
# Sum:1 to 10 numbers
'''total=0
i=1
while(i<=10):
    total = total+i
    i=i+1
print(total)'''


#Exersise 1
'''number = int(input("Enter any number:"))
Total=0
i = 1
while(i<=number):
    Total += i
    i = i+1
print(Total)'''


#Exersise 2(addition of digit which present in number )
'''number = input("Enter any number:")
#int(number[i])     
i=0
total = 0
while(i < len(number)):
    total += int(number[i])
    i =i+1
print(total)'''

#Exersise(find letters how many time repeated in word)
name =input("Enter your name:")
temp_var = ""
i=0
while(i <= len(name)):
    if name[i] not in temp_var:
        temp_var += name[i]
        print(name.count(name[i]))
    i=i+1
    
    
    
               
               
