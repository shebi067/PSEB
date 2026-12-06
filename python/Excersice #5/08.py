# Exercise 8: Vehicle rent
# Make a class Vehicle with name , rent_per_day and rent(days) . Make Car give 10%
# off when rented for 7 days or more, and Bike add a Rs. 200 helmet charge. Both must use
# super().rent(days) .



class Vehicle:
    def __init__(self, name, rent_per_day):
        self.name = name
        self.rent_per_day = rent_per_day
    def rent(self, days):
        return self.rent_per_day * days

class Car(Vehicle):
    def rent(self, days):
        total = super().rent(days)
        if days >= 7: # weekly discount
            total = total * 0.9
        return total

class Bike(Vehicle):
    def rent(self, days):
        return super().rent(days) + 200 

car = Car("Corolla", 8000)
bike = Bike("Honda 125", 1500)

print(car.rent(3))
print(car.rent(7))
print(bike.rent(2))