# BANKING APPLICATION

balance = 0.0
transactions = []


def deposit(amt):
    global balance
    if amt <= 0:
        print("Please enter a valid amount!")
        return

    balance += amt
    transactions.append(f"Deposited : {amt}/-")
    print(f"{amt}/- deposited successfully!!")


def withdraw(amt):
    global balance
    if amt <= 0:
        print("Please enter a valid amount!")
        return

    if balance < amt:
        print("Your balance is low!!")
    else:
        balance -= amt
        transactions.append(f"Withdrawn : {amt}/-")
        print(f"{amt}/- withdrawn successfully!!")


def checkbalance():
    if balance == 0.0:
        print("zero Balance")
    else:
        print(f"Current Balance : {balance}/-")


def checktransactionhistory():
    if not transactions:
        print("No transactions found!!")
    else:
        print("\n========== TRANSACTION HISTORY ==========")
        for i, transaction in enumerate(transactions, start=1):
            print(f"{i}. {transaction}")

        # Count deposits and withdrawals
        deposit_count = sum(1 for t in transactions if "Deposited" in t)
        withdraw_count = sum(1 for t in transactions if "Withdrawn" in t)

        print("\n========== SUMMARY ==========")
        print(f"Total Deposits     : {deposit_count}")
        print(f"Total Withdrawals  : {withdraw_count}")


def calculate_interest():
    """Calculate simple interest on current balance."""
    if balance <= 0:
        print("No balance available to calculate interest.")
        return

    rate = float(input("Enter annual interest rate (%): "))
    years = float(input("Enter number of years: "))

    interest = (balance * rate * years) / 100
    print(f"Interest earned after {years} years: {interest:.2f}/-")
    print(f"Final Amount: {balance + interest:.2f}/-")


def reset_account():
    """Reset balance and transaction history."""
    global balance, transactions

    confirm = input("Are you sure you want to reset account? (yes/no): ").lower()
    if confirm == "yes":
        balance = 0.0
        transactions.clear()
        print("Account reset successfully!")
    else:
        print("Reset cancelled.")


def export_statement():
    """Save transaction history to a text file."""
    with open("bank_statement.txt", "w") as file:
        file.write("========== BANK STATEMENT ==========\n")
        file.write(f"Current Balance: {balance}/-\n\n")

        if not transactions:
            file.write("No transactions found.\n")
        else:
            for i, transaction in enumerate(transactions, start=1):
                file.write(f"{i}. {transaction}\n")

    print("Bank statement saved as 'bank_statement.txt'")


def menu():
    while True:
        print("\n" + "-" * 60)
        print("                     BANK MANAGEMENT SYSTEM")
        print("-" * 60)
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate Interest")
        print("6. Export Statement to File")
        print("7. Reset Account")
        print("8. Exit")
        print()

        choice = input("Enter your choice: ")

        if choice == '1':
            amt = float(input("Enter amount to deposit: "))
            deposit(amt)

        elif choice == '2':
            amt = float(input("Enter amount to withdraw: "))
            withdraw(amt)

        elif choice == '3':
            checkbalance()

        elif choice == '4':
            checktransactionhistory()

        elif choice == '5':
            calculate_interest()

        elif choice == '6':
            export_statement()

        elif choice == '7':
            reset_account()

        elif choice == '8':
            print("Thank you for using our banking application!!")
            break

        else:
            print("Invalid choice!! Please try again.")


# Start the application
menu()