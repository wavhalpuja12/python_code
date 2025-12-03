class BankAccount:
    def rate_of_interest(self):
        print("general bank interest")
        
class Saving_Account:
    def rate_of_interest(self):
        print("Saving account interest 4%")
class CurrentAccount:
    def rate_of_interest(self):
        print("Current account interest is 3%")
        
        
obj1 = Saving_Account()
obj1.rate_of_interest()
obj2 = CurrentAccount()
obj2.rate_of_interest()