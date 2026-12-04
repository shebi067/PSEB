# Exercise 12: Shopping cart
# Make a class Product with name and price . Make a class Cart with add(product,
# qty) , remove(name) , total() and show() . Adding the same product again must
# increase its quantity. Give 10% off when the total is more than Rs. 5000.


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = {} # product name -> [product, qty]
    def add(self, product, qty=1):
        if product.name in self.items:
            self.items[product.name][1] += qty
        else:
            self.items[product.name] = [product    , qty]
    def remove(self,         name):
        if name in self.items:
            del self.items[name]
    def total(self):
        amount = 0
        for product, qty in self.items.values():
            amount += product.price * qty
        if amount > 5000: # 10% off on big orders
            amount = amount * 0.9
        return amount
    def show(self):
        for product, qty in self.items.values():
            print(f"{product.name} x {qty} = {product.price * qty}")
        print("Total:", self.total())

bag = Product("School Bag", 2500)
pen = Product("Pen", 50)
book = Product("Notebook", 300)
cart = Cart()
cart.add(bag, 2)
cart.add(pen, 4)
cart.add(book, 3)
cart.add(pen, 2)
cart.show()

print("---")
cart.remove("School Bag")
cart.show()
