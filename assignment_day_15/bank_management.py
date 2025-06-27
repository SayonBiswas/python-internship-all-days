"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Create a class BankAccount with:
data members (attributes) (Initialized using __init__):
    account_holder_name (str)
    current_balance (float)

Methods:
    deposit(amount): Add amount to current_balance.
    withdraw(amount): Subtract if current_balance is sufficient.
    check_balance(): Return current_balance.
    display_summary(): Print holder name and current_balance.
"""

class BankAccount:
    def __init__(self, account_holder_name, current_balance):
        self.account_holder_name = account_holder_name
        self.current_balance = current_balance
    
    def deposit(self, amount):
        self.current_balance += amount
    
    def withdraw(self, amount):
        self.current_balance -= amount
    
    def check_balance(self):
        print(f"Current balance: {round(self.current_balance, 3)}\n")
    
    def display_summary(self):
        print(f"Account Holder Name: {self.account_holder_name} \nCurrent Balance in the Account: {round(self.current_balance, 3)}\n")

bankaccount1 = BankAccount("Rajesh", 123456.045)
bankaccount1.display_summary()

bankaccount1.deposit(30000.00)
bankaccount1.check_balance()

bankaccount1.withdraw(45000.00)
bankaccount1.check_balance()

bankaccount1.display_summary()

