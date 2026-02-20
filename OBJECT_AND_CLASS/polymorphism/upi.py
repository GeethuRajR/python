class Payment:
    def __init__(self,cash):
        self.cash=cash
    def pay(self):
        print(f"payment of ",{self.cash})

class Creditcard(Payment):
    pass
    def pay(self):
        print(f"{self.cash},payment is done by credit card")

class Upi(Payment):
    pass
    def pay(self):
        print(f"{self.cash},payment is done by upi")

class Netbanking(Payment):
    pass
    def pay(self):
         print(f"{self.cash},payment is done by netbanking")

def print_pay(pays):
    pays.pay()

creditcard=Creditcard(20000)
upi=Upi(25000)
netbanking=Netbanking(22500)

print_pay(creditcard)
print_pay(upi)
print_pay(netbanking)