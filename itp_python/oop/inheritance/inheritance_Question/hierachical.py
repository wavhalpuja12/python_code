class Employee:
    def __init__(self,emp_name,):
        self.emp_name = emp_name
    
    def show_name(self):
        print("name:{self.name}")
    
class Manager(Employee):
    def __init__(self, emp_name):
        super().__init__(emp_name)
    def show_role(self):
         print("manager of sales Department") 
          
class Developer(Employee):
    def __init__(self, emp_name):
        super().__init__(emp_name)
        
    def show_role(self):
        print("Developer of IT Department")  
        
        
obj1 = Manager("Puja")
obj1.show_role()
obj2 = Developer("Ankita")  
obj2.show_role()  