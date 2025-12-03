class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
class Student(Person):
    def __init__(self, name, age,roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number
        
class Result(Student):
    def __init__(self, name, age, roll_number,marks):
        super().__init__(name, age, roll_number)
        self.marks = marks
        
    def average(self,):
        total = sum(self.marks)
        avg = total/len(self.marks)
        print(f"average of three subject marks:{avg} ")
        
result_obj = Result("puja",22,12,[20,20,20])
result_obj.average()
        