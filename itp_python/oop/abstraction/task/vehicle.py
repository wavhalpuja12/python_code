from abc import ABC ,abstractmethod

class Vehicle(ABC):
    def Vehicle_info(self):
        print("This is a vehicle")

    @abstractmethod
    def max_speed(self):
        pass
    
class Car(Vehicle):
    def max_speed(self):
        print("Max speed is 180km/h")
        
class Bike(Vehicle):
    def max_speed(self):
        print("Max speed is 120km/h")
        
obj1 = Car()
obj2 = Bike()
obj1.max_speed()
obj2.max_speed()