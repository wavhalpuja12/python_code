class Students:
    def __init__(self,marks1,marks2):
        self.marks1 = marks1
        self.marks2 = marks2
        
    def __add__ (self,new):
        tn1 = self.marks1 + new.marks1
        tn2 = self.marks2 + new.marks2
        return Students(tn1,tn2)
    
    def showMarks(self):
        print(f" marks1 = {self.marks1}, marks2 = {self.marks2}")
    
student1 = Students(50,70)
student2 = Students(80,90)
allmarks = student1 + student2
allmarks.showMarks()

