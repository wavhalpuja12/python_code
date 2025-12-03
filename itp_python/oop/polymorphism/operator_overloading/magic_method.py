

# ************Subtraction******
'''
class Subtraction:
    def __init__(self,value):
        self.value = value
        
    def __sub__(self,others):
        return self.value - others.value
    
a = Subtraction(10)
b = Subtraction(40)
print(a-b)
'''

# ************class Multiplier******

'''
    def __init__(self,value):
        self.value = value
        
    def __mul__(self,others):
        return self.value * others.value
    
a = Multiplier(10)
b = Multiplier(40)
print(a * b)
'''

# ************True Division******
'''
class Divider:
    def __init__(self, value):
        self.value = value

    def __truediv__(self, other):
        return self.value / other.value

a = Divider(10)
b = Divider(4)
print(a / b)  
'''

# ************Floor Division******
'''
class FloorDivider:
    def __init__(self, value):
        self.value = value

    def __floordiv__(self, other):
        return self.value // other.value

a = FloorDivider(10)
b = FloorDivider(4)
print(a // b)  # Output: 2
'''

# ***********modulo Division******
'''
class Modulo:
    def __init__(self, value):
        self.value = value

    def __mod__(self, other):
        return self.value % other.value

a = Modulo(10)
b = Modulo(3)
print(a % b)  # Output: 1
'''

# ***********Power Division******
'''
class Power:
    def __init__(self, value):
        self.value = value

    def __pow__(self, other):
        return self.value ** other.value

a = Power(2)
b = Power(3)
print(a ** b)  # Output: 8
'''
# ***********Equality Division******
'''
class EqualCheck:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return self.value == other.value

a = EqualCheck(5)
b = EqualCheck(5)
print(a == b)  # Output: True'''

# ***********Less than******
'''
class LessThanCheck:
    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        return self.value < other.value

a = LessThanCheck(3)
b = LessThanCheck(7)
print(a < b)  # Output: True
'''
# ***********Greater than******

class GreaterThanCheck:
    def __init__(self, value):
        self.value = value

    def __gt__(self, other):
        return self.value > other.value

a = GreaterThanCheck(9)
b = GreaterThanCheck(4)
print(a > b)  # Output: True

