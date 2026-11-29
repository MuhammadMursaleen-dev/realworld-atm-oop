from datetime import datetime

class BankAccount:
    _next_account_number = 1001  # Class variable to auto-generate account IDs

    def __init__(self, owner: str, pin: str, balance: float = 0.0):
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("PIN must be exactly 4 digits.")
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_number = BankAccount._next_account_number
        BankAccount._next_account_number += 1
        self.owner = owner
        self._pin = pin  # Underscore signals private/sensitive attribute
        self.balance = balance
        self.transactions: list[str] = []
        if balance > 0:
            self._record_transaction(f"Initial deposit: +Rs. {balance:.2f}")
    def verify_pin(self, entered_pin: str) -> bool:
        return self._pin == entered_pin
    def _record_transaction(self, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] {message} | Balance: Rs. {self.balance:.2f}")
    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self._record_transaction(f"Deposited: +Rs. {amount:.2f}")
    def withdraw(self, amount: float, pin: str) -> None:
        if not self.verify_pin(pin):
            raise ValueError("Invalid PIN.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self._record_transaction(f"Withdrew: -Rs. {amount:.2f}")
    def transfer(self, target_account: "BankAccount", amount: float, pin: str) -> None:
        if target_account.account_number == self.account_number:
            raise ValueError("Cannot transfer to the same account.")
        # Reuse existing withdraw and deposit methods (DRY principle)
        self.withdraw(amount, pin)
        target_account.deposit(amount)
        self._record_transaction(f"Transferred Rs. {amount:.2f} to Acc #{target_account.account_number}")
    def get_statement(self) -> list[str]:
        return self.transactions
    def __str__(self) -> str:
        return f"Acc #{self.account_number} | Owner: {self.owner} | Balance: Rs. {self.balance:.2f}"

class SavingsAccount(BankAccount):
    def __init__(self, owner: str, pin: str, balance: float = 0.0, interest_rate: float = 0.05):
        super().__init__(owner, pin, balance)
        self.interest_rate = interest_rate
    def apply_interest(self) -> float:
        interest = self.balance * self.interest_rate
        if interest > 0:
            self.deposit(interest)
            self._record_transaction(f"Interest applied ({self.interest_rate * 100}%): +Rs. {interest:.2f}")
        return interest

class Bank:
    def __init__(self, name: str):
        self.name = name
        self.accounts: dict[int, BankAccount] = {}
    def create_account(self, owner: str, pin: str, initial_deposit: float = 0.0, is_savings: bool = False) -> BankAccount:
        if is_savings:
            account = SavingsAccount(owner, pin, initial_deposit)
        else:
            account = BankAccount(owner, pin, initial_deposit)
        self.accounts[account.account_number] = account
        return account
    def get_account(self, account_number: int) -> BankAccount:
        account = self.accounts.get(account_number)
        if not account:
            raise ValueError(f"Account #{account_number} not found.")
        return account

def main() -> None:
    bank = Bank("National Bank system")
    
    while True:
        print(f"\n=== {bank.name} ===")
        print("1. Open New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. View Bank Statement")
        print("6. Apply Savings Interest")
        print("7. Exit")

        choice = input("Select an option: ")
        try:
            if choice == "1":
                owner = input("Owner Name: ")
                pin = input("Set 4-digit PIN: ")
                deposit = float(input("Initial Deposit: "))
                acc_type = input("Account Type (1 = Current, 2 = Savings): ")
                acc = bank.create_account(owner, pin, deposit, is_savings=(acc_type == "2"))
                print(f"Account created! Your Account Number is: {acc.account_number}")
            elif choice == "2":
                acc_num = int(input("Enter Account Number: "))
                acc = bank.get_account(acc_num)
                amount = float(input("Enter Deposit Amount: "))
                acc.deposit(amount)
                print(f"Success! New Balance: Rs. {acc.balance:.2f}")
            elif choice == "3":
                acc_num = int(input("Enter Account Number: "))
                acc = bank.get_account(acc_num)
                pin = input("Enter PIN: ")
                amount = float(input("Enter Withdraw Amount: "))
                acc.withdraw(amount, pin)
                print(f"Success! New Balance: Rs. {acc.balance:.2f}")
            elif choice == "4":
                sender_num = int(input("Your Account Number: "))
                receiver_num = int(input("Recipient Account Number: "))
                sender = bank.get_account(sender_num)
                receiver = bank.get_account(receiver_num)
                pin = input("Enter Your PIN: ")
                amount = float(input("Transfer Amount: "))
                sender.transfer(receiver, amount, pin)
                print(f"Transferred Rs. {amount:.2f} to {receiver.owner}!")
            elif choice == "5":
                acc_num = int(input("Enter Account Number: "))
                acc = bank.get_account(acc_num)
                print(f"\n--- Statement for {acc} ---")
                for entry in acc.get_statement():
                    print(entry)
            elif choice == "6":
                acc_num = int(input("Enter Savings Account Number: "))
                acc = bank.get_account(acc_num)
                if isinstance(acc, SavingsAccount):
                    earned = acc.apply_interest()
                    print(f"Interest of Rs. {earned:.2f} added! New Balance: Rs. {acc.balance:.2f}")
                else:
                    print("This feature is only for Savings Accounts.")
            elif choice == "7":
                print("Thank you for banking with us!")
                break
            else:
                print("Invalid option.")
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
