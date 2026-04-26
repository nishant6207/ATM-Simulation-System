from utils import balance

def withdraw(amount):
    amount = float(input("Enter the amount to withdraw: "))
    if sum(balance) >= amount:
        balance.append(-amount)
        print("Withdrawal successful.\nCurrent balance: ₹", sum(balance))
    else:
        print("Insufficient funds.\nCurrent balance: ₹", sum(balance))