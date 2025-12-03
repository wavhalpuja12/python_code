#Show ticket pricing
age = int(input("Enter your age:"))
if(age<=0):
    print("you are not waticing movie")
elif(1<age<=3):
    print("Ticket is free")
elif(3<age<=10):
    print("Ticket price is 150 rupes")
elif(10<age<=60):
    print("Ticket price is 250 rupes")
else:
    print("Ticket price is 200 rupes ")
     

