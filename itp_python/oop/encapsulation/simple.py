class BankAccount:
    def __init__(self,accNo,name,balance):
        self.__accNo=accNo #Instance Variables
        self.__name=name
        self.__balance=balance

    def showData(self):
        print(f"acc no={self.__accNo},name={self.__name},balance={self.__balance}")

ba=BankAccount(910000123,"Rakesh",90000)
new_ba=BankAccount(678982,"Jack",20000)
ba.showData() #o/p = acc no=910000123,name=Rakesh,balance=90000
new_ba.showData() #o/p = acc no=678982,name=Jack,balance=20000