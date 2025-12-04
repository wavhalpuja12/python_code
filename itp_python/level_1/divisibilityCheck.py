'''6.	Divisibility Check
Write a program that takes a number from the user and checks:
o	If divisible by 3 → print "Divisible by 3"
o	If divisible by 5 → print "Divisible by 5"
o	If divisible by both → print "Divisible by 3 and 5"
o	Otherwise → print "Not divisible by 3 or 5"
'''

num = int(input("Enter the number:"))

if(num%3==0 and num %5 !=0):
    print(num,"Divisible by 3")
    
elif(num%5==0 and num %3 !=0):
    print(num,"Divisible by 5")
    
elif(num%3==0 and num %5 ==0):
    print(num,"Divisible by 3 and 5 both")
    
else:
    print("Not divisible by 3 or 5")