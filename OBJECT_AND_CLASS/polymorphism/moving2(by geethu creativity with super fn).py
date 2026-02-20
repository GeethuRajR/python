class Vehicles:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
        print(f"{self.brand} {self.model} drive")
class Car(Vehicles):
    pass

class Ship(Vehicles):
    pass
    def move(self):
        super().move()
        print("sail")
class Bike(Vehicles):
    pass
    def move(self):
        super().move()
        print("ride")

def print_move(moves):
    moves.move()

car=Car("Mahindra","Thar")
ship=Ship("RMS","Titanic")
bike=Bike("Herohonda","Himalayan")

print_move(car)
print_move(ship)
print_move(bike)

