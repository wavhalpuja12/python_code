class Admin:
    def __init__(self,name):
        self.name = name
        
    def empinfo(self):
        print(f"admin name is {self.name}")
        
class User(Admin):
    def __init__(self, name, password):
        super().__init__(name)
        self.password =password
        
    def userData(self):
        super().empinfo()
        print(f"admin password  is : {self.password}")
        
obj1 =User("puja","456dcfg")
obj1.userData()



