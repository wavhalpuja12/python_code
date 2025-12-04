'''8.	ATM Withdrawal
Ask the user to enter the balance and withdrawal amount. If withdrawal amount ≤ balance, deduct it and print remaining balance, else print "Insufficient Balance".
'''
balance = int(input("Enter user balance:"))
withdrwal = int(input("Enter withdrwal amount:"))
if(balance>withdrwal):
        remBalance = balance - withdrwal
        print("remaining balance is",remBalance)
else:
        print("Insufficient balance")

