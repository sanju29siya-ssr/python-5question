balance = 10000  # Initial Balance (can be changed)

amount = int(input("Enter withdrawal amount: "))

if amount % 100 != 0:
    print("Withdrawal failed! Amount must be a multiple of 100.")
elif amount > balance:
    print("Withdrawal failed! Insufficient balance.")
else:
    balance -= amount
    print("Withdrawal successful!")
    print("Updated Balance: ₹", balance)
