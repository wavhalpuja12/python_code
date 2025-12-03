class Animal:
    def sound(self):
        print("Animals makes sound")
        
class Dog(Animal):
    def sound(self):
        print("Dog Barks")
    
class Cat(Animal):
    def sound(self):
        print("Cat meows")
        
s1 = Cat()
s1.sound()
s2 = Dog()
s2.sound()
    