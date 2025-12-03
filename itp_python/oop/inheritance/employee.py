class Employee:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def empinfo(self):
        print(f"employee name is {self.name} and age {self.age}")
        
class Salary(Employee):
    def __init__(self, name, age, salary):
        super().__init__(name,age)
        self.salary =salary
        
    def empData(self):
        super().empinfo()
        print(f"employee salary is : {self.salary}")
        
obj1 =Salary("puja", 21, 600000)
obj1.empData()



