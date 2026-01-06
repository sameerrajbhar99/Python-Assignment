# Q1. Create a BankAccount class with attributes account_number, owner_name, and balance.
# Add methods to deposit, withdraw, and check_balance.

class BankAccount:
    def __init__(self,account_number, owner_name, balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def Deposite(self,amount): 
        self.balance += amount
        print(f"{amount} Deposited successfully.")

    def Withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} Withdrawn successfully.")
        else:
            print("Insufficient balance!")

    def CheckBalance(self):
        print(f"Current Balance = {self.balance}")

p1 = BankAccount(12333,"sameer",800)


p1.Deposite(200)
p1.Withdraw(300)
p1.CheckBalance()