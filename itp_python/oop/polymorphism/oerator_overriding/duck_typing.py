#3.Duck Typing:-
class Laptop:
    def unit_consumption(self):
        print("Laptop needs electricity and consumes 10units per month.")

class Mobile:
     def unit_consumption(self):
        print("Mobile needs electricity and consumes 10units per month.")

def show_data(obj):
    obj.unit_consumption()

a=Laptop()
b=Mobile()

show_data(a)
show_data(b)