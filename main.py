from deposit import deposit
from withdraw import withdraw
from display_balance import display_balance
from statement import statement

def atm():
    while True:
        print("\nWelcome to the ATM Simulation!")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Display Balance")
        print("4. View Statement")
        print("5. Exit")
        
        choice = input("Please select an option: ")
        
        if choice == '1':
            deposit(0)  
        elif choice == '2':
            withdraw(0)  
        elif choice == '3':
            display_balance()
        elif choice == '4':
            statement()
        elif choice == '5':
            print("Thank you for using ATM. Have a nice day!")
            break
        else:
            print("Invalid option. Please try again.")
atm()