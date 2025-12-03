from abc import ABC,abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
    def company():
        print("Company :ABC Pvt Ltd")
        
class FullTimeEmployee(Employee):
    def __init__(self ,monthly_salary):
        self.monthly_salary = monthly_salary
    def calculate_salary(self):
        print(f"monthly salary is:{self.monthly_salary}")
        
class PartTimeEmployee(Employee):
    def __init__(self, hourly_rate,hours_worked):
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
        
    def calculate_salary(self):
        total = self.hourly_rate* self.hours_worked
        print("part time salary are:",total)
    
obj1 = FullTimeEmployee(50000)
obj2 = PartTimeEmployee(300,50)
obj1.calculate_salary()
obj2.calculate_salary()