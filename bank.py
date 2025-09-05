"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
class BankAccount:
    bank_accounts = {}
    def __init__(self, acct_number, name,balance):
        self.acct_number = acct_number
        self.name = name
        self.balance = balance
    def register_account(self):
        if self.acct_number in self.bank_accounts:
            return f"Account {self.acct_number}  already exists"
        else:
            self.bank_accounts[self.acct_number] = self.name
            return self.acct_number


li = BankAccount(123, 'pim', 4000)         
li.register_account()
print(li.acct_number)
print()