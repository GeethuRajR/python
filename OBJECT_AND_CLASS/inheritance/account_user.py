name=str(input("enter the name:"))
balance=int(input("enter the balance:"))
interest=int(input("enter the interest:"))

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

account=Account(name,balance,interest)
account.print_details()

