class Students:
    def __init__(self, math, science, english):
        self.math = math
        self.science = science
        self.english = english
        

    def __add__(self, other):
        total_math = self.math + other.math
        total_science = self.science + other.science
        total_english = self.english + other.english
        return Students(total_math, total_science, total_english)

    def showMarks(self):
        print(f"Math = {self.math}, Science = {self.science}, English = {self.english}")

# Creating 5 student objects
student1 = Students(50, 70, 85)
student2 = Students(80, 90, 75)
student3 = Students(60, 65, 80)
student4 = Students(55, 60, 70)
student5 = Students(45, 75, 65)

# Adding all five students' marks
totalMarks = student1 + student2 + student3 + student4 + student5

# Displaying the total marks
totalMarks.showMarks()




# ********************logical method*************
'''
List of Magical Methods 
    +  __add__(self,other) = a+b
    -  __sub__(self,other) = a-b
    * __mul__(self,other) = a*b
    / __truediv__(self,other) = a/b
    // __floordiv__(self,other)= a//b
    %  __mod__(self,other) = a%b
    ** __pow__(self,other) = a**b
    == __eq__(self,other) = a==b
    <  __lt__(self,other) = a<b
    >  __gt__(self,other) = a>b
    
    '''
    
    # run time polymorphis
    # complite time polymorphis
    
    
''' polymorphism type
    1. method overloading
    
    2. method overriding:
        -child class methis will be overriden 
        -methos overriding in python occurs when sub class define mrthod with same name and parameter 
        as method in its parent class their by replacing or overiding the parent class method behaviour.
        - The version of method that gets executed detemine  at run time based on object type not the reference which makes it
        form of runtime polymorphism. ex. father son_marry("sita") method override by son("gita") .
        
    3. duck Typing:(Python uses duck typing to support polymorphism. If different classes implement 
        the same method, Python treats them interchangeably:)
        -refers to programming style in which object pass to a method support all the 
        attribute exxpected from it at the run time
       - is not about object type its about one attribute and one method object support
    '''
   