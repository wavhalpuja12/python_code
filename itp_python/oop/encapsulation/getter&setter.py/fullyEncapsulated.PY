
#Getter and Setter Methods we can update/modify data of a class. 
#Getter method() = when we want values from class then getter methods are important
#Setter Method()=when we want to set values of a class then setter methods are imp. 
class BankAccount:
    def __init__(self,accNo,name,balance):
        self.__accNo=accNo #Instance Variables
        self.__name=name
        self.__balance=balance

    #Getter Methods = always starts with 'get'
    def getAccNo(self):
        return self.__accNo #only value of private data member is returned
    
    def getName(self):
        return self.__name
    
    def getBalance(self):
        return self.__balance
    
    #Setter Methods= always starts with 'set' to set the values for object attributes

    def setAccNo(self,accNo):
        self.__accNo=accNo #Instance Variable

    def setName(self,name):
         self.__name=name #Instance Variable
    
    def setBalance(self,balance):
         self.__balance=balance #Instance Variable
ba=BankAccount(123,"Pranav",10000)

#updating Values
ba.setAccNo(678123)
ba.setName("Virat k")
ba.setBalance(10000)

print(f"The Acc No is={ba.getAccNo()} and name of Acc holder is ={ba.getName()}. Balance  of Acc is = {ba.getBalance()}")
#o/p = The Acc No is=678123 and name of Acc holder is =Virat k.Balance  of Acc is = 10000