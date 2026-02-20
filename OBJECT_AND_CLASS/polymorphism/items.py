class Item:
    pass
    # def __init__(self,name,price):
    #     self.name=name
    #     self.price=price
    # def price(self):
    #     print(f"{self.item} and its price is {self.price}")

class Grocery(Item):
    def __init__(self,name,price,tax):
        self.name = name
        self.price = price
        self.tax=tax
    def price(self):
        return final_price=self.price+self.tax
        print(f"{self.name} and its price is {final_price}")

class Electronic(Item):
    def __init__(self,name,price,tax):
        self.name = name
        self.price = price
        self.tax=tax
    def price(self):
        final_price=self.price+self.tax
        print(f"{self.name} and its price is {final_price}")

class Cloth(Item):
    def __init__(self,name,price,tax):
        self.name = name
        self.price = price
        self.tax=tax
    def price(self):
        finalprice=self.price+self.tax
        print(f"{self.name} and its price is {final_price}")

def print_price(prices):
    prices.price()

grocery=Grocery("potato",100,30)
electronic=Electronic("laptop",63000,2000)
cloth=Cloth("jeans",450,50)

print_price(grocery)
print_price(electronic)
print_price(cloth)