class Student:
    def __init__(self, marks):
        self.__marks = marks
        
        
    def getmethod(self):
        return self.__marks
    def setmethod(self, marks):
        self.marks= marks
        
obj = Student(200)

obj.setmethod(795)
print(f"person marks is {obj.getmethod()}")

