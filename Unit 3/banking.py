# Design a BankAccount class with private balance
# ( __
# balance), protected account number, transaction
# history list, and class variables tracking total accounts and
# bank interest rate. Implement deposit(), withdraw()
# (with overdraft protection), transfer() between two
# account objects, @classmethod to update interest rate, and
# @staticmethod to validate account numbers. Build an
# interactive CLI menu to manage multiple accounts.



class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, acc_no, balance):
        self.name = name
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(acc):
        return acc.isdigit() and len(acc) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit: " + str(amount))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            self.history.append("Withdraw: " + str(amount))
            print("Withdrawal successful!")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful!")

    def show_balance(self):
        print("Name:", self.name)
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated!")
        else:
            print("Invalid rate!")

    def show_history(self):
        print("History:", self.history)


accounts = {}

while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            name = input("Enter name: ")
            acc = input("Enter 10 digit account number: ")

            if not BankAccount.validate_account(acc):
                print("Invalid account number!")
            elif acc in accounts:
                print("Account already exists!")
            else:
                balance = float(input("Enter initial balance: "))
                if balance < 0:
                    print("Invalid balance!")
                else:
                    accounts[acc] = BankAccount(name, acc, balance)
                    print("Account created!")

        elif ch in [2, 3, 5, 6]:
            acc = input("Enter account number: ")

            if acc not in accounts:
                print("Account not found!")
                continue

            obj = accounts[acc]

            if ch == 2:
                obj.deposit(float(input("Enter amount: ")))
            elif ch == 3:
                obj.withdraw(float(input("Enter amount: ")))
            elif ch == 5:
                obj.show_balance()
            elif ch == 6:
                obj.show_history()

        elif ch == 4:
            a = input("Sender account: ")
            b = input("Receiver account: ")

            if a in accounts and b in accounts and a != b:
                amount = float(input("Enter amount: "))
                accounts[a].transfer(accounts[b], amount)
            else:
                print("Invalid accounts!")

        elif ch == 7:
            rate = float(input("Enter interest rate: "))
            BankAccount.update_interest(rate)

        elif ch == 8:
            print("Total Accounts:", BankAccount.total_accounts)
            print("Interest Rate:", BankAccount.interest_rate, "%")

        elif ch == 9:
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid input!")
