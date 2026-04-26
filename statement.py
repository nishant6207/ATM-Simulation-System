from utils import balance

def statement():
    print("Transaction history:")
    for i, transaction in enumerate(balance):
        if transaction > 0:
            print(i+1,"Deposit: ₹", (transaction))
        else:
            print(i+1,"Withdrawal: ₹", (-transaction))
    print("Current balance: ₹", sum(balance))