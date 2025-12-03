'''      Person
        /     /
   Teacher    Student
        \     /
    ResearchStudent '''


class  Person:
    def __init__(self,name):
        self.name = name
        print("class Person initialized")
        
    def pMethod(self):
        print("person method")
        
        
class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)    
        print("class Teacher initialized")
        
    def tMethod(self):
        print("teacher method")
        
class Student(Person):
    def __init__(self, name):
        super().__init__(name)
        print("class Student initialized")
        
    def sMethod(self):
        print("student method")
    
class ResearchStudent(Teacher,Student):
    def __init__(self, name):
        super().__init__(name)

        print("class ResearchStudent initialized")
        
    def rMethod(self):
        self.pMethod()  
        self.tMethod()
        self.sMethod()

        print("Research method")
        
obj1 = ResearchStudent("puja")
obj1.rMethod()

    