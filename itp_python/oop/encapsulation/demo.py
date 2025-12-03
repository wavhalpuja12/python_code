# privae(__),protected(_), public

class Encap:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        print("1.This is Encap Class Constructor..!")

    def showData(self):
        print(f"Value of a={self.a},value of b={self.b}")

e=Encap(10,20)
e.showData() #o/p = Value of a=10,value of b=20 as it is a Public parameters/variables
print("value of A=",e.a)