class student:
    location = "pune"
    def __init__(self,roll_no,name,course):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        
    def studentDetails(self):
        return(f"roll_no : {self.roll_no}\n name : {self.name}\n course : {self.course}\n location:{self.location}")
    
stu = student(1,"puja","AI&DS")
# print(stu.location)
print(stu.studentDetails())
        