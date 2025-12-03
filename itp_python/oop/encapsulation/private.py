# 2.Private()
class Encap:
    def __init__(self,a,b):
        self.__a = a
        self.__b = b
        print("1.This is Encap Class Constructor..!")

    def showData(self):
        print(f"Value of a={self.__a},value of b={self.__b}")
e=Encap(20,30)
# print("value of A=",e.a) #we're accessing variable/param outside the class
e.showData()