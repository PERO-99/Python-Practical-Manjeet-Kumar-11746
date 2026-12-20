# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 3 - Object-Oriented Programming in Python
# Question Number : 3.1 - Multi-Account Banking Application
# ==============================================================================

"""Multi-account banking CLI demonstrating encapsulation, class/static methods."""


class BankAccount:
    """Represents a bank account with private balance and transaction history."""

    total_accounts = 0
    bank_interest_rate = 4.5  # Annual percentage rate

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be 6-12 alphanumeric characters.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.transaction_history = [f"Account opened with balance Rs. {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        """Validate that account number is 6-12 alphanumeric characters."""
        return acc_no.isalnum() and 6 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        """Update bank-wide interest rate."""
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.bank_interest_rate = new_rate

    def get_balance(self) -> float:
        """Return current private balance."""
        return self.__balance

    def deposit(self, amount: float) -> bool:
        """Deposit positive amount into account."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount:.2f} | Bal: Rs. {self.__balance:.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraw amount with overdraft protection."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print(f"Overdraft protection: insufficient funds (balance: Rs. {self.__balance:.2f}).")
            return False
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew Rs. {amount:.2f} | Bal: Rs. {self.__balance:.2f}")
        return True

    def transfer(self, target_account: "BankAccount", amount: float) -> bool:
        """Transfer funds from this account to target_account."""
        if self is target_account:
            print("Cannot transfer to the same account.")
            return False
        if self.withdraw(amount):
            target_account.deposit(amount)
            self.transaction_history[-1] = (
                f"Transferred Rs. {amount:.2f} to {target_account._account_number} | Bal: Rs. {self.__balance:.2f}"
            )
            target_account.transaction_history[-1] = (
                f"Received Rs. {amount:.2f} from {self._account_number} | Bal: Rs. {target_account.get_balance():.2f}"
            )
            return True
        return False

    def display_summary(self) -> None:
        """Print account details and transaction history."""
        print(f"\nAccount: {self._account_number} | Holder: {self.holder_name}")
        print(f"Balance: Rs. {self.__balance:.2f} | Bank Interest Rate: {self.bank_interest_rate}%")
        print("Transactions:")
        for entry in self.transaction_history:
            print(f"  - {entry}")


def main() -> None:
    print("==========================================")
    print("  Unit 3 | Q3.1 Multi-Account Banking App ")
    print("  Manjeet Kumar | ERP: RU-25-11746        ")
    print("==========================================")

    accounts = {
        "ACC1001": BankAccount("ACC1001", "Manjeet Kumar", 5000.0),
        "ACC1002": BankAccount("ACC1002", "Aarav Sharma", 3000.0),
    }

    while True:
        print(f"\nTotal Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.bank_interest_rate}%")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Between Accounts")
        print("5. Update Bank Interest Rate")
        print("6. View Account Summary")
        print("7. Exit")

        choice = input("Choose option (1-7): ").strip()

        if choice == "1":
            acc_no = input("New Account No (6-12 alphanumeric): ").strip().upper()
            name = input("Holder Name: ").strip()
            bal = float(input("Initial Balance: ").strip())
            try:
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"Account {acc_no} created.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "2":
            acc_no = input("Account No: ").strip().upper()
            amt = float(input("Deposit Amount: ").strip())
            if acc_no in accounts and accounts[acc_no].deposit(amt):
                print("Deposit successful.")
            elif acc_no not in accounts:
                print("Account not found.")
        elif choice == "3":
            acc_no = input("Account No: ").strip().upper()
            amt = float(input("Withdraw Amount: ").strip())
            if acc_no in accounts and accounts[acc_no].withdraw(amt):
                print("Withdrawal successful.")
            elif acc_no not in accounts:
                print("Account not found.")
        elif choice == "4":
            src = input("From Account No: ").strip().upper()
            dst = input("To Account No: ").strip().upper()
            amt = float(input("Transfer Amount: ").strip())
            if src in accounts and dst in accounts:
                if accounts[src].transfer(accounts[dst], amt):
                    print("Transfer completed.")
            else:
                print("One or both accounts not found.")
        elif choice == "5":
            rate = float(input("New Interest Rate (%): ").strip())
            try:
                BankAccount.update_interest_rate(rate)
                print(f"Interest rate updated to {BankAccount.bank_interest_rate}%.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "6":
            acc_no = input("Account No (or 'all'): ").strip().upper()
            if acc_no == "ALL":
                for acc in accounts.values():
                    acc.display_summary()
            elif acc_no in accounts:
                accounts[acc_no].display_summary()
            else:
                print("Account not found.")
        elif choice == "7":
            print("Exiting Banking Application. Goodbye!")
            break
        else:
            print("Invalid option. Choose 1-7.")


if __name__ == "__main__":
    main()
