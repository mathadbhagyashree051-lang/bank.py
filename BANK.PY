name = input("Enter customer name: ")
balance = float(input("Enter initial balance: "))
deposit = float(input("Enter deposit amount: "))
balance = balance + deposit

withdraw = float(input("Enter withdrawal amount: "))
if balance - withdraw >= 2000:
    balance = balance - withdraw
    print("Withdrawal successful")
else:
    print("Cannot withdraw: minimum balance of Rs.2000 required")

print("Customer:", name)
print("Updated balance: Rs.", balance)