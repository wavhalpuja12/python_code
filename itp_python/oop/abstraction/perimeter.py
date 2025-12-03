#task- find Perimeter of Circle = 2*3.14*r

from abc import ABC, abstractmethod

class Shape:
    @abstractmethod
    def perimeter(self):
        pass
    
class Circle(Shape):
    def  __init__(self,r):
        super().__init__()
        self.r = r
        
    def perimeter(self):
        print(" perimeter of circlr :",2*3.14* self.r)
        
obj1 = Circle(5)
obj1.perimeter()
        
    
