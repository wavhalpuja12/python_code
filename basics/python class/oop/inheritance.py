# class Vehicle:
#     def __init__(self,weight,color,prize):
#         self.weight=weight
#         self.color=color
#         self.prize=prize
#     def printInfo(self):
#         print(self.weight,self.color,self.prize,end=" ")
# # x= Vehicle(230,"blue",4000000)
# # x.printInfo()
# class Bus(Vehicle):
#     def __init__(self,weight,color,prize,length):
#         super().__init__(weight,color,prize)
#         self.length=length
#     def printInfo(self):
#         super().printInfo()
#         print(self.length)
# # y = Bus(200,"black",50000)
# # y.printInfo()


# class Minibus(Bus):
#     def __init__(self,weight,color,prize,length):
#         super().__init__(weight,color,prize,length)
        
# b = Minibus(344,"black",67788,67)
# b.printInfo()


    
            # *****multiple inhiritance*****
    

# class Calculation1:
#     def Summation(self,a,b):
#         return a+b
# class calculation2:
#     def Multiplication(self,a,b):
#         return a*b
# class Derived(Calculation1,calculation2):
#     def Divide(self,a,b):
#         return a/b
# d = Derived()

# print(d.Summation(10,20))   
# print(d.Multiplication(10,20))   
# print(d.Divide(10,20))    


# class Animal:
#     def speak(self):
#         print("Animal speaking")
        
# class Dog(Animal):
#     def bark(self):
#         print("dog barking")
# class cat(Animal):
#     def meow(self):
#         print("cat meow")
# a=Dog() 
# a.bark()
# c=cat()
# c.meow()
# c.speak()

#    *****overidding*****

# class Bank:
#     def getRoi(self):
#         return 10
# class SBI(Bank):
#     def getRoi(self):
#         return 7
# class ICIC(Bank):
#     def getRoi(self):
#         return 8
# a =Bank()
# print("Bank rate of interest:",a.getRoi())
# b =SBI()
# print("SBI rate of interest:",b.getRoi())
# c =ICIC()
# print("ICIC rate of interest:",c.getRoi())
    
    
# Create a class Shape with a method getArea()

# class Shape:
#     def __init__(self,length,breath):
#         self.length = length
#         self.breath = breath
#     def printInfo(self):
#         print(self.length,self.breath)
# class Rectangle(Shape):
    
#     def __init__(self,length,breath):
#         super().__init__(length,breath)
#     def getArea(self):
#         return self.length*self.breath
#     def getPerimeter(self):
#         return 2*self.length+2*self.breath
# # a =Shape()
# b = Rectangle(2,3)
# print("Area of rectangle:",b.getArea())
# print("perimeter of rectangle:",b.getPerimeter())
# b.printInfo()
    
    # ****single level inheritance****
    
# class Person:
#     def speak(self):
#         print("say hello")
# class Student(Person):
#     def speak(self):
#         print("Hi! I am a student")
# # a = Person()
# # a.speak() 
# b = Student()
# b.speak()    
        
        # ****multilevel inheritance*****
        
# class Vehicle:
#     def start(self):
#         print("start")
# class Car(Vehicle):
#     def drive(self):
#         print("drive")
# class Electriccar(Car):
#     def start(self):
#         print("Starting electric car")

# a = Electriccar()
# a.start()




# class Animal:
#     def eat(self):
#         print("eat")
# class Bird(Animal):
#     def fly(self):
#         print("fly")
# class Penguin(Bird):
#     def fly(self):
#         print("sorry I cannot fly")
# a= Penguin()
# b=Bird()
# a.eat()
# a.fly()
# b.fly





# class Person:
#     def eat(self):
#         print("eat")
# class Student(Person):
#     def study(self):
#         print("fly")
# class Undergrandstudent(Student):
#     def study(self):
#         print("I am eatting ramen")
# a= Undergrandstudent()
# b=Student()
# a.eat()
# a.study()
# b.study()



            #  multiple inheritence
            
            
# class Drawable:
#     def draw(self):
#         print("draw a circle")
# class Scalable:
#     def scale(self):
#         print("scale a circle")
# class Circle(Drawable,Scalable):
#     def circle(self):
#         pass
    
# a= Circle()
# a.draw()
# a.scale()



# class Playabale:
#     def play(self):
#         print("playing MP3")
# class Recordable:
#     def record(self):
#         print("recording MP3")
#     def stopRecord(self):
#         print("stop recording MP3") 
# class MP3Player(Playabale ,Recordable):
#     pass

# a = MP3Player()
# a.play()
# a.record()
# a.stopRecord
        
    
   
class Vehicle:
    def start(self):
        print("starting flying car")
        
        
class Flyable:
    def fly(self): 
        print("flying a car")
    
class Flyingcar(Vehicle,Flyable):
    pass
a = Flyingcar()
a.fly()
a.start()


