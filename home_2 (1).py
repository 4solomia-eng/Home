import random

print("Welcome to our bank!")
account_number = int(input("Enter your account number: "))

class BankAccount:
    def __init__(self, account_number):
        self.account_number = account_number
        self.balance = random.randint(0, 100000)
        print(f"On your BankAccount-{self.account_number}: {self.balance}")

    def deposit(self):
        choice = input("Do you want to deposit money? (yes/no) ")
        if choice.lower() == "yes":
            deposit_amount = int(input("How much do you want to deposit? "))
            self.balance += deposit_amount
            print(f"New balance on BankAccount-{self.account_number}: {self.balance}")
        else:
            print("No deposit made. Moving on.")

    def withdraw(self):
        choice_withdraw = input("Do you want to withdraw money? (yes/no) ")
        if choice_withdraw.lower() == "yes":
            withdraw_amount = int(input("How much do you want to withdraw? "))
            if withdraw_amount <= self.balance:
                self.balance -= withdraw_amount
                print(f"New balance: {self.balance}")
            else:
                print("Insufficient funds. No withdraw made")
        else:
            print("No withdraw made. Moving on.")

my_account = BankAccount(account_number)
my_account.deposit()
my_account.withdraw()

print("Thank you for visiting our bank!")