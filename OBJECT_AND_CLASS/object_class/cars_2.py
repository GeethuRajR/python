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
car1=Cars("swift","blue",55000)
car2=Cars("ferari","green","75000")
car3=Cars("bmw","black",87000)
print(car1.model,car1.colour,car1.price)
print(car2.model,car2.colour,car2.price)
print(car3.model,car3.colour,car3.price)
car1.start()
car2.move()
car3.stop()
# print(car2.model,car2.colour,car2.price)
# car2.start()
# car2.move()
# car2.stop()
# print(car3.model,car3.colour,car3.price)
# car3.start()
# car3.move()
# car3.stop()