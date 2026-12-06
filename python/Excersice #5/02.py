# Exercise 2: Rectangle calculator
# Make a class Rectangle with length and width . Add three methods: area() ,
# perimeter() and is_square() (True when both sides are equal). Test it with a 10 × 4 and
# a 5 × 5 rectangle.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def is_square(self):
        return self.length == self.width
        

react1 = Rectangle(10, 4)
print("Area:", react1.area(), "Perimeter:", react1.perimeter(), "Is Square:", react1.is_square())
react2 = Rectangle(5,5)
print("Area:", react2.area(), "Perimeter:", react2.perimeter(), "Is Square:", react2.is_square())
