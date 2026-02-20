class Saving_account:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def print_details(self):
        print(f"{self.name},balance is {self.balance}")

class Account(Saving_account):

    def __init__(self,name,balance,interest):
        super().__init__(name,balance)
        self.interest=interest
    def print_details(self):
        super().print_details()
        print(f"{self.balance} and its interest rate is {self.interest}")

account1=Account("Geethu",50000,25000)
account1.print_details()

