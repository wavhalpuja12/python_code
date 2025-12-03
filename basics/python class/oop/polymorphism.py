# 1. Method Overloading:
    
# class Calculator:
#     def add(self,a,b=None,c=None):
#         if b is not None and c is not None:
#             return a+b+c
#         elif b is not None:
#             return a+b
#         else:
#             return a
        
# x = Calculator()
# print(x.add(2))
# print(x.add(2,3))
# print(x.add(2,3,4))





# 2) METHOD OVERRIDING(own implementation)

# class Animal:
#     def sound(self):
#         print("Animal sounds")
# class Dog(Animal):
#     def sound(self):
#         print("dog barking")
# class Cat(Animal):
#     def sound(self):
#         print("cat meows")
# a = [Animal(),Dog(),Cat()]
# for a in a:
#     a.sound()



# class Shape:
#     def area(self):
#         pass
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         x=3.14
#         return 3.14*self.radius**2
# class Rectangle(Shape):
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         return self.length*self.width
# class Triangle(Shape):
#     def __init__(self,base,height):
#         self.base=base
#         self.height=height
#     def area(self):
        
#         return 1/2*self.base*self.height
    
# s = [Circle(3),Rectangle(2,3),Triangle(3,5)]
# for s in s:
#    print(s.area())

 


# class Filehandler:
#     def read(self):
#         pass
#     def write(self):
#         pass
# class Textfiles(Filehandler):
#     def read(self):
#         print("reading text file")
#     def write(self):
#         print("writing text file")
# class CSVfiles(Filehandler):
#     def read(self):
#         print("reading csv file")
#     def write(self):
#         print("writing csv file")
# class JSONfiles(Filehandler):
#     def read(self):
#         print("reading JSON file")
#     def write(self):
#         print("writing JSON file")
        
# a=[Filehandler(),Textfiles(),CSVfiles(),JSONfiles()]
# for a in a:
#     a.read()
#     a.write()



class Bankaccounts:
    def depositing(self):
        pass
    def withdrawing(self):
        pass
class Savingaccounts(Bankaccounts):
    def depositing(self):
        print("deposit money")
    def withdrawing (self):
        print("withdraw money")
class Checkingaccount(Bankaccounts):
    def depositing(self):
        print("deposit money")
    def withdrawing(self):
        print("withdraw money")
class Fixeddepodit(Bankaccounts):
    def depositing(self):
        print("deposit money")
    def withdrawing(self):
        print("withdraw money")
        
a=[Bankaccounts(),Savingaccounts(),Checkingaccount(),Fixeddepodit()]
for a in a:
    a.depositing()
    a.withdrawing()


        