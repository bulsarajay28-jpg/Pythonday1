
import json
import os

FILE_NAME = "bank_data.json"



def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}



def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(accounts, file, indent=4)


accounts = load_data()

def create_account():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Account Holder Name: ")
    balance = float(input("Enter Initial Deposit: "))

    if balance < 0:
        print("Invalid deposit amount!")
        return

    accounts[acc_no] = {
        "name": name,
        "balance": balance
    }

    save_data()
    print("Account Created Successfully!")


def deposit():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        amount = float(input("Enter Deposit Amount: "))

        if amount <= 0:
            print("Invalid amount!")
            return

        accounts[acc_no]["balance"] += amount
        save_data()

        print("Money Deposited Successfully!")
    else:
        print("Account Not Found!")


def withdraw():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        amount = float(input("Enter Withdrawal Amount: "))

        if amount <= 0:
            print("Invalid amount!")
        elif amount > accounts[acc_no]["balance"]:
            print("Insufficient Balance!")
        else:
            accounts[acc_no]["balance"] -= amount
            save_data()
            print("Money Withdrawn Successfully!")
    else:
        print("Account Not Found!")


def check_balance():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account Holder:", accounts[acc_no]["name"])
        print("Available Balance: Rs.", accounts[acc_no]["balance"])
    else:
        print("Account Not Found!")


def display_accounts():
    if not accounts:
        print("No Accounts Available!")
        return

    for acc_no, details in accounts.items():
        print("\nAccount Number:", acc_no)
        print("Account Holder:", details["name"])
        print("Balance: Rs.", details["balance"])


while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Display All Accounts")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        check_balance()

    elif choice == "5":
        display_accounts()

    elif choice == "6":
        print("Thank You for Using Our Bank!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
