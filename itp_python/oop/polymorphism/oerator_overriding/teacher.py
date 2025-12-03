class Person:
    def work(self):
        print("A person can eork ")
        
class Teacher(Person):
    def work(self):
        print("A teacher teaches student ")
    
s1 = Person()
s2 = Teacher()
s1.work()
s2.work()