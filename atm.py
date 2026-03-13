# ATM Kiosk Simulation

balance = 5000
correct_pin = "1234"

# Function to verify PIN
def verify_pin():
    attempts = 3

    while attempts > 0:
        pin = input("Enter your ATM PIN: ")

        if pin == correct_pin:
            print("PIN verified successfully.\n")
            return True
        else:
            attempts -= 1
            print("Incorrect PIN. Attempts left:", attempts)

    print("Card blocked due to too many wrong attempts.")
    return False


# Function to check balance
def check_balance():
    print("Your current balance is:", balance)


# Function to deposit money
def deposit():
    global balance
    amount = int(input("Enter amount to deposit: "))
    balance += amount
    print("Amount deposited successfully.")
    print("Updated balance:", balance)


# Function to withdraw money
def withdraw():
    global balance
    amount = int(input("Enter amoun\t to withdraw: "))

    if amount <= balance:
        balance -= amount
        print("Please collect your cash.")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance.")


# ATM Menu
def atm_menu():
    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid choice. Try again.")


# Start ATM
if verify_pin():
    atm_menu()
