from utils import balance

def deposit(amount):
    amount = float(input("Enter the amount to deposit: "))
    balance.append(amount)
    print("Deposit successful.\nCurrent balance: ₹", sum(balance))