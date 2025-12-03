# .Protected(_)
class Encap:
    def __init__(self,a,b,c):
        self.__a = a
        self.__b = b
        self._c=c
        print("1.This is Encap Class Constructor..!")

    def showData(self):
        print(f"Value of a={self.__a},value of b={self.__b},value of c={self._c}")
        
class Child(Encap):
    def __init__(self, a, b, c):
        super().__init__(a, b, c)
        
    def displayData(self):
        print(f"this is child class and value if c={self._c}")
e=Child(20,30,40)
e.displayData()


# print("value of C=", e.c)*************not accessible outside the class but accessible in derived class and single level inheritance