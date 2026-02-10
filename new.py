class Car:
    def __init__(self,make,model,price):
        self.make = make
        self.model = model
        self.price = price
    def price_with_tax(self,tax_percentage):
        return self.price+(tax_percentage*self.price)
car1 = Car('Mazda','Axela',25000)
print(car1.price_with_tax(0.3))
car2 = Car('Toyota','prado TZG', 8900000)
