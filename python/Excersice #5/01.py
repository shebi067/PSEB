# Exercise 1: Mobile phone class
# Make a class Mobile with brand , model and price . Add a method show() that prints
# the phone like Samsung A15: Rs. 45000 . Make 3 objects and call show() on each.

class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
    
    def show(self):
        print(f"{self.brand} {self.model}: Rs. {self.price}")     


mob = Mobile("Samsung", "A15", 45000)
mob1 = Mobile("Infinix", "Hot 40", 38000)
mob2 = Mobile("Tecno", "Spark 20", 32000)
mob.show()
mob1.show()
mob2.show()