class Person:
    def __init__(self, age):
        self.__age = age
        
        
    def getmethod(self):
        return self.__age
    def setmethod(self, age):
        self.__age= age
        
obj = Person(20)

obj.setmethod(22)
print(f"person age is {obj.getmethod()}")

