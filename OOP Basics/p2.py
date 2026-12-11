class BankAccount:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Depositing... Current balance: ₹{self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawing... Current balance: ₹{self.balance:.2f}")
        else:
            print("Insufficient funds.")
            
account = BankAccount(10000)
account.deposit(5000)
account.withdraw(9000)
account.withdraw(1500)  