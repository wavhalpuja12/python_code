'''
10.	Discount Calculator
A shop gives discount based on amount:
•	More than 5000 → 20% discount
•	2000–5000 → 10% discount
•	Below 2000 → No discount
Calculate final bill.
'''
amount = int(input("Enter amount:"))
if(amount>=5000):
    discount = amount *(20/100)
    print("discount amount", discount)
    final_bill = amount - discount
    print("final bill is", final_bill)
        
elif(amount>=2000):
    discount = amount *(10/100)
    print("discount amount", discount)
    final_bill = amount - discount
    print("final bill is", final_bill)
else:
    print("final bill is",amount)
    
