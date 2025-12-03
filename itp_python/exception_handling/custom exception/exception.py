class LowBalanceException(Exception): 
    pass 
try:
    # balance = 10000
    # withdraw = 20000
    balance = 50000
    withdraw = int(input("Enter the amount to withdraw="))

    if withdraw <= balance:
      new_balance = balance - withdraw
      print(f"Account got Debited by {withdraw} and current balance is={new_balance}")
    else:
     raise LowBalanceException 

except LowBalanceException: 
    print("Exception Occured: Insufficient Balance.")

finally: 
    
   print("The current balance is=",new_balance)