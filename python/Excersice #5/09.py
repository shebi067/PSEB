# Exercise 9: Shapes with an abstract class
# Make an abstract class Shape with an abstract method area() and a normal method
# describe() . Make Circle , Rectangle and Triangle . Put one of each in a list, call
# describe() on each in a loop, and print the total area

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    def describe(self):
        print(f"{self.__class__.__name__} with area {self.area()}")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return round(3.14 * self.radius ** 2, 2)

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width= width
    def area(self):
        return self.length * self.width

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5 * self.base * self.height


shapes = [Circle(5), Rectangle(4, 6), Triangle(10, 3)]
total = 0
for s in shapes:
    s.describe() 
    total += s.area()

print("Total area:", total)
