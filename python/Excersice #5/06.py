# Exercise 6: Temperature with a setter
# Make a class Temperature with a private __celsius . Add get_celsius() ,
# set_celsius() and to_fahrenheit() . The setter must refuse any value below -273.15
# (absolute zero) and keep the old value.


class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius
        self.set_celsius(celsius)

    def get_celsius(self):
        return self.__celsius

    def set_celsius(self, value):
        if value < -273.15:
            print("Too cold! Below Absolute Zero")
        else:
            self.__celsius = value

    def to_fahrenheit(self):
        return self.__celsius * 9/5 + 32

t = Temperature(37)
print(t.get_celsius(), t.to_fahrenheit())
t.set_celsius(-300)
print(t.get_celsius())
t.set_celsius(100)
print(t.to_fahrenheit())
