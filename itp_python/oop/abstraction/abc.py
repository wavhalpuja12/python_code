from abc import ABC,abstractmethod

class Shape(ABC):
    @abstractmethod #Decorator
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,r):
        super().__init__()
        self.r=r

    def area(self):
        print("Area of Circle=",3.14 * self.r* self.r)

c = Circle(8)
c.area() #o/p = Area of Circle= 78.5