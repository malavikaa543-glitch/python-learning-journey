balance = 5000
print("Welcome to XELIOA Bank\n")

while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Balance:", balance)

    elif choice == 2:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit successful")
            print("Updated Balance:", balance)
        else:
            print("Invalid deposit amount")

    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdrawal successful!")
            print("Updated Balance:", balance)
        else:
            print("Invalid amount or insufficient balance")

    elif choice == 4:
        print("Thank you for using XELIOA Bank!")
        break

    else:
        print("Invalid choice. Please try again.")