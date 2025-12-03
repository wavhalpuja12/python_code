class BankAccount:
    def __init__(self,account_number,balance,):
        self.account_number = account_number
        self.balance = balance
        
    def deposit(self,amount):
        self.balance+=amount
        print(f"updated balance is:{self.balance}")
        
        
class SavingAccount(BankAccount):
    def __init__(self, account_number, balance):
        super().__init__(account_number, balance)
        
    def add_interest(self):
        super().deposit(1200)
        interest = self.balance * 0.05
        self.balance += interest
        print(f"New balance: {self.balance}")
  
obj1 = SavingAccount(23334,5000)
obj1.add_interest()