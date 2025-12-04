''' check number is prime or not'''

# def prime_num(num):
#     count = 0
#     for i in range(2,num):
#         if(n%i==0):
#             count+=1
#     if(count==0):
#         print("number is prime")
#     else:
#         print("not prime number")
# n = int(input("Enter number:"))
# prime_num(n)
    
'''Ask the user to enter the balance and withdrwal amount . if withrwal amount smaller than balance, 
  then deduct it and print remaining balance else print "Insufficient balance"'''
#   Atm Withdrwal
  
# def atmWithdrwal(balance,withdrwal):
#     if(balance>withdrwal):
#         remBalance = balance - withdrwal
#         print("remaining balance is",remBalance)
        
#     else:
#         print("Insufficient balance")

# balance = int(input("Enter user balance:"))
# withdrwal = int(input("Enter withdrwal amount:"))
# atmWithdrwal(balance,withdrwal)



''' Dicount Calculator- 5000>20% and 2000>10% and less no diccount and calculate final bill '''

# def discountCalculator(amount):
#     if(amount>=5000):
#         discount = amount *(20/100)
#         print("discount amount", discount)
#         final_bill = amount - discount
#         print("final bill is", final_bill)
        
#     elif(amount>=2000):
#         discount = amount *(10/100)
#         print("discount amount", discount)
#         final_bill = amount - discount
#         print("final bill is", final_bill)
#     else:
#         print("final bill is",amount)
    
# amount = int(input("Enter amount:"))
# discountCalculator(amount)


''' print character count of following string '''

text = "welcometoitp"
def strcount(text):
    char_count = {}
    for ch in text:
        char_count[ch] = char_count.get(ch, 0) + 1
    print(char_count)

strcount(text)