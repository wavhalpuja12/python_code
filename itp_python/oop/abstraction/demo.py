# 4.Abstraction 
class Shape:
    def area(self):
        print("This is Shape Class")

class Circle(Shape):
    def __init__(self,r):
        super().__init__()
        self.r=r

    def area(self):
        print("Area of Circle=",3.14 * self.r* self.r)

c = Circle(5)
c.area() #o/p = Area of Circle= 78.5
