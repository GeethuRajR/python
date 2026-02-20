class Item:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def price(self):
        print(f"{self.name} and its actual price is {self.price}")

class Grocery(Item):
    def __init__(self,name,price,tax):
        super().__init__(name,price)
        self.tax=tax
    def final_price(self):
        final_price=self.price+self.tax
        print(f"{self.name} and its price is {final_price}")

class Electronic(Item):
    def __init__(self, name, price, tax):
        super().__init__(name, price)
        self.tax = tax
    def final_price(self):
        final_price = self.price + self.tax
        print(f"{self.name} and its price is {final_price}")

class Cloth(Item):
    def __init__(self, name, price, tax):
        super().__init__(name, price)
        self.tax = tax
    def final_price(self):
        final_price = self.price + self.tax
        print(f"{self.name} and its price is", final_price)

def print_final_price(finalprices):
    finalprices.price()

grocery=Grocery("potato",100,20)
electronic=Electronic("laptop",63000,2000)
cloth=Cloth("jeans",450,50)

print_final_price(grocery)
print_final_price(electronic)
print_final_price(cloth)