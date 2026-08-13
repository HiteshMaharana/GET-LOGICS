# ATM SIMMULATION:
# CHECK BALANCE
# WITHDRAW MONEY
# EXIT


balance = 10000   # initial balance

while True:
    print("\n----- ATM MENU -----")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            print("Your current balance is:", balance)

        case 2:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Please collect your cash.")
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance!")

        case 3:
            print("Thank you for using ATM 😊")
            break

        case _:
            print("Invalid choice! Please try again.")