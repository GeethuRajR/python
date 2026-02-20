class Cars:
    def __init__(self,model,colour,price):
        self.model=model
        self.colour=colour
        self.price=price
    def start(self):
        print(self.model,"car started")
    def move(self):
        print(self.model,"car moved")
    def stop(self):
        print(self.model,"car stopped")
car=Cars("swift","blue",55000)
print(car.model,car.colour,car.price)
car.start()
car.move()
car.stop()