# from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def calculate_area(self):
#         pass
# @abstractmethod
# def calculate_perimeter(self):
#     pass
# class Rectangle(Shape):
#     def __init__(self, width, height):(constructor)
#         self.width = width
#         self.height = height
#     def calculate_area(self):
#         return self.height*self.width
#     def calculate_perimeter(self):
#         return 2*(self.height+self.width)
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
#     def calculate_area(self):
#         return 3.14*self.radius*self.radius
#     def calculate_perimeter(self):
#         return 2 * 3.14 * self.radius
# # Creating objects of the concrete classes
# rectangle = Rectangle(5, 10)
# circle = Circle(7)
# # Using the abstract methods defined in the Shape class
# print(rectangle.calculate_area()) # Output: 50
# print(rectangle.calculate_perimeter()) # Output: 30
# print(circle.calculate_area()) # Output: 153.86
# print(circle.calculate_perimeter()) # Output: 43.96



# 2)
# from abc import ABC, abstractmethod
# class Animal(ABC):
#     def __init__(self, name):
#         self.name = name
#     @abstractmethod
#     def make_sound(self):
#         pass
#     def sleep(self):
#         print(f"{self.name} is sleeping.")
# class Dog(Animal):
#     def make_sound(self):
#         print(f"{self.name} barks.")
# class Cat(Animal):
#     def make_sound(self):
#         print(f"{self.name} meows.")
# # Creating objects of the concrete classes
# dog = Dog("Buddy")
# cat = Cat("Whiskers")
# # Using the abstract method and concrete methods
# dog.make_sound() # Output: Buddy barks.
# dog.sleep() # Output: Buddy is sleeping.
# cat.make_sound() # Output: Whiskers meows.
# cat.sleep()


# 3)

from abc import ABC, abstractmethod
class AbstractClassExample(ABC):
    @abstractmethod
    def abstract_method(self):
        pass
    def concrete_method(self):
        print("This is a concrete method.")
# Attempting to create an instance of the abstract class will raise an error
# obj = AbstractClassExample()
# Creating a subclass that inherits from the abstract class
class SubclassExample(AbstractClassExample):
    def abstract_method(self):
        print("Implementation of the abstract method.")
# The concrete method from the abstract class can be optionally overridden
    def concrete_method(self):
        print("Overridden concrete method.")
# Creating an instance of the subclass
obj = SubclassExample()
# Calling the abstract method and concrete method
obj.abstract_method() # Output: Implementation of the abstract method.
obj.concrete_method() # Output: Overridden concrete method.
