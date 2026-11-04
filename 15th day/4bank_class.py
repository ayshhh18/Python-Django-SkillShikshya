class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: Rs. {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Withdrawn: Rs. {amount}")

    def current_balance(self):
        return self.balance


# Each account has its own attributes.
account1 = BankAccount("Ayush", "1001", 1000)
account2 = BankAccount("Ram", "1002", 500)

account1.deposit(500)
account1.withdraw(200)

print(f"{account1.account_holder}'s balance: Rs. {account1.current_balance()}")
print(f"{account2.account_holder}'s balance: Rs. {account2.current_balance()}")