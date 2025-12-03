class Shape:
    def area(self):
        print("area cannot be determind ")
        
class Rectangle(Shape):
    def __init__(self,length,breath):
        self.breath = breath
        self.length = length
        super().__init__()
    def area(self):
        
        rect = self.length * self.breath
        print("area of rectangle is :", rect)
    
s1 = Rectangle(12,4)
s1.area()