from abc import ABC ,abstractmethod
class Payment:
    @abstractmethod
    def pay_amount(self):
        pass
class CreditCardPayment(Payment):
   
    def pay_amount(self):
        print("Payment done using Credit Card")
        
class UPIPayment(Payment):
    
    def pay_amount(self):
        print("Payment done using UPI")
    
obj1 = CreditCardPayment()
obj2 = UPIPayment()
obj1.pay_amount()
obj2.pay_amount()