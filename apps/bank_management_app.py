"""
Scenario: Build a banking application that allows customers to create accounts, deposit money, withdraw money, and transfer funds.
Requirements:
Create a BankAccount class.
Add attributes: account number, account holder, and balance.
Implement deposit and withdrawal methods.
Hide the balance using encapsulation.
Create SavingsAccount and CheckingAccount classes that inherit from BankAccount.
Override a method to calculate interest for savings accounts.
Prevent withdrawals when the balance is insufficient.
Handle invalid transactions using exceptions.
OOP concepts: Encapsulation, inheritance, polymorphism, method overriding.
Bonus: Allow customers to transfer money between accounts.
"""


class BankAccount:
    def __init__(self, account_number, account_holder, balance, interest_rate=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance
        self.interest_rate = interest_rate

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.__balance:
            raise ValueError("Insufficient funds.")

        self.__balance -= amount

    def calculate_interest(self):
        return self.__balance * (self.interest_rate / 100)


class SavingsAccount(BankAccount):
    def __init__(
        self,
        account_number,
        account_holder,
        balance,
        interest_rate=5,
        minimum_balance=1000,
    ):
        super().__init__(account_number, account_holder, balance, interest_rate)
        self.minimum_balance = minimum_balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")

        super().deposit(amount)

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if self.get_balance() - amount < self.minimum_balance:
            raise ValueError("Minimum balance requirement violated.")

        super().withdraw(amount)

    # Calculate interest
    def calculate_interest(self):
        if self.interest_rate < 0:
            raise ValueError("Interest rate cannot be negative.")

        return super().calculate_interest()

    # Apply interest
    def apply_interest(self):
        interest = self.calculate_interest()
        self.deposit(interest)

        print(f"Interest added: {interest}")


class CheckingAccount(BankAccount):

    def __init__(self, account_number, account_holder, balance, transaction_fee=10):

        super().__init__(account_number, account_holder, balance, interest_rate=0)

        self.transaction_fee = transaction_fee

    def withdraw(self, amount):

        total = amount + self.transaction_fee

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if total > self.get_balance():
            raise ValueError("Insufficient funds including transaction fee.")

        super().withdraw(total)


account = BankAccount("101", "Abebe", 5000)

savings = SavingsAccount("102", "Mekdes", 10000)

checking = CheckingAccount("103", "Dawit", 8000)

# Bank account
account.deposit(1000)

# Savings account
savings.withdraw(2000)

# Checking account
checking.withdraw(10000)

print(account.get_balance())
print(savings.get_balance())
print(checking.get_balance())

print(savings.calculate_interest())
print(checking.calculate_interest())
