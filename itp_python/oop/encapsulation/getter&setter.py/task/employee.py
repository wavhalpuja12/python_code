class Employee:
    def __init__(self, salary):
        self.__salary = salary
        
        
    def getmethod(self):
        return self.__salary
    def setmethod(self, salary):
        self.salary= salary
        
obj = Employee(200000)

obj.setmethod(795433)
print(f"person salary is {obj.getmethod()}")

