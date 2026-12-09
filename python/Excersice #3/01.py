balance = 10000
history = []
# Q1:ATM
while True:
    print("\n--- Simple ATM ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        amount = int(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            history.append(f"Deposited: {amount}")
            print(f"Deposited {amount}. Current balance: {balance}")
        else:
            print("Invalid amount. Enter a positive number.")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Invalid amount. Enter a positive number.")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            history.append(f"Withdrew: {amount}")
            print(f"Withdrew {amount}. Current balance: {balance}")

    elif choice == "3":
        print(f"Current balance: {balance}")

    elif choice == "4":
        print("\nTransaction History:")
        if not history:
            print("No transactions recorded.")
        else:
            for entry in history:
                print(entry)
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")