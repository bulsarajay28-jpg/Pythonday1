#ATM withdrawal check: sufficient balance or not
balance = float(input("Enter your account balance: "))
withdrawal = float(input("Enter the amount you want to withdraw: "))

if withdrawal <= balance:
    print("Sufficient balance.")
else:
    print("Insufficient balance.")