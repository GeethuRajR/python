class Vehicles:
    pass

class Car(Vehicles):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f"{self.brand} {self.model} drive")

class Ship(Vehicles):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f"{self.brand} {self.model} sail")

class Bike(Vehicles):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f"{self.brand} {self.model} ride")

def print_move(moves):
    moves.move()

car = Car("Mahindra", "Thar")
ship = Ship("RMS", "Titanic")
bike = Bike("Herohonda", "Himalayan")

print_move(car)
print_move(ship)
print_move(bike)






