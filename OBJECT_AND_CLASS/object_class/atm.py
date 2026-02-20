# name=str(input("enter the name:"))
# balance=int(input("enter the balance:"))
#
# class Atm:
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def deposit(self):
#         deposit_amount = int(input("enter the deposit amount:"))
#         self.balance+=deposit_amount
#         print("Balance is:",{self.balance}+{deposit_amount})
#     def withdraw(self):
#         withdrawal_amount = int(input("enter the withdrawal money:"))
#         if balance>withdrawal_amount:
#             print("insufficient balance")
#         else:
#             print("Balance is",{self.balance}-{withdrawal_amount})
#     def current_balance(self):
#         print("The current_balance is:",balance)
# atm=Atm(name,balance)
# transaction=input("enter the transaction(1,2,3):")
# if transaction==1:
#         atm.deposit()
# elif transaction==2:
#         atm.withdraw()
# elif transaction==3:
#         atm.current_balance()
# else:
#         print("invalid")

name = input("Enter your name: ")
balance = int(input("Enter your starting balance: "))

class Atm:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self):
        deposit_amount = int(input("Enter the deposit amount: "))
        self.balance += deposit_amount
        print("Deposit successful.")
        print("New Balance is:", self.balance)

    def withdraw(self):
        withdrawal_amount = int(input("Enter the withdrawal amount: "))
        if withdrawal_amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= withdrawal_amount
            print("Withdrawal successful.")
            print("Remaining Balance is:", self.balance)

    def current_balance(self):
        print("The current balance is:", self.balance)


atm = Atm(name, balance)


while True:
    print("\nChoose Transaction:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    transaction = input("Enter the transaction number (1-4): ")

    if transaction == "1":
        atm.deposit()
    elif transaction == "2":
        atm.withdraw()
    elif transaction == "3":
        atm.current_balance()
    elif transaction == "4":
        print("Thank you for using the ATM. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
