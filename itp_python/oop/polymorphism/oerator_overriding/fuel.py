class  Vehicle:
    def fuel_type(self):
        print("Vehicle uses fuel")
        
class Car(Vehicle):
    def fuel_type(self):
        print("car uses petrol or diesel")
        
class Bike(Vehicle):
    def fuel_type(self):
        print("Bike uses petrol")
        
b1 = Car()
b2 = Bike()
b1.fuel_type()
b2.fuel_type()

        
        
        
