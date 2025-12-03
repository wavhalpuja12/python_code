              #  ENCAPSULATION
        
#1) class Base:
#     def __init__(self):
#         # protected member
#         self._a=2  
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         print("calling protected member of base class:",self._a)
#         self._a=3
#         print("calling modified member of base class:",self._a)
             
# obj1=Derived()
# obj2=Base()
# print("Accessing protected member of obj1:",obj1._a)
# print("Accessing protected member of obj1:",obj2._a)



# 2)

# class Base:
#     def __init__(self):
#         self.a="GeeksForGeeks"
#         self.__c="GeeksForGeeks"
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         print("calling private member of base class:")
#         print(self.__c)

# obj1=Base()
# print(obj1.a)
        
        
# 3)

class BankAccount:
    def __init__(self,account_number):
        self.__accountNumber = account_number
        self.__balance = 0

    def getBalance(self):

        return self.__balance
    
    def deposit(self,amount):
        self.__balance = self.__balance+amount
        print(f"{amount}.0 Rs deposited Successfully in account {self.__accountNumber}")

    
    def withdraw(self,amount):
        if(self.__balance>amount):
            self.__balance = self.__balance-amount
            print(f"{amount}.0 Rs Withdraw Successfully From account {self.__accountNumber}")
        else:
            print("Insufficient Balance")


obj1 = BankAccount(132)
print(f"Account Balance: {obj1.getBalance()}.0 Rs")

obj1.deposit(10000)
print(f"Account Balance: {obj1.getBalance()}.0 Rs")

obj1.withdraw(15000)
print(f"Account Balance: {obj1.getBalance()}.0 Rs")


                    

