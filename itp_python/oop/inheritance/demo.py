class Demo:
    def __init__(self):
        print("Its demo class")
        
    def demomethod(self):
        print(" demo method")
        
class BranchA(Demo):
    def __init__(self):
        super().__init__()
        print("class branchA")
        
    def branchAmethod(self):
        print(" branchAmethod branchA")
        
class BranchB(Demo):
    def __init__(self):
        super().__init__()
        print("class branchB")
        
    def branchBmethod(self):
        print(" branchBmethod branchB")
    

class Hybrid(BranchA,BranchB):
    def __init__(self):
        super().__init__()
        print("hybrid class")
        
    def hybridmethod(self):
        self.branchAmethod()
        self.branchBmethod()
        print("hybrid method")
        
        
data = Hybrid()
data.hybridmethod()