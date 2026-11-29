# 🏦 National Bank System (Python OOP)

A real-world Object-Oriented Programming (OOP) banking and ATM simulation built in Python. This project demonstrates core backend design principles including encapsulation, inheritance, composition, input validation, and timestamped transaction logging.

---

## ✨ Key Features

- **🔐 PIN-Protected Security:** Validates 4-digit numeric PINs before withdrawals or fund transfers.
- **🆔 Auto-Generated Account Numbers:** Automatically assigns unique sequential account IDs (`1001`, `1002`, ...) using class variables.
- **💳 Current & Savings Accounts:** Supports standard accounts and interest-bearing `SavingsAccount` types via inheritance.
- **➕ Deposit & ➖ Withdraw:** Validates positive amounts and prevents overdrafts with structured `ValueError` handling.
- **🔄 Account-to-Account Transfers:** Safely moves funds between accounts while preventing self-transfers.
- **📜 Timestamped Bank Statements:** Records every transaction with exact date, time, and updated balance.
- **💰 Automated Savings Interest:** Calculates and credits interest exclusively for savings accounts.

---

## 🏗️ OOP Architecture

| Class | Role & Concepts Used |
| :--- | :--- |
| **`BankAccount`** | Base class handling account state, PIN verification (`_pin`), deposits, withdrawals, transfers, and transaction history. |
| **`SavingsAccount`** | Inherits from `BankAccount` using `super().__init__()` and adds `interest_rate` and `apply_interest()`. |
| **`Bank`** | Manager class using composition (`dict[int, BankAccount]`) to create, store, and retrieve accounts by account number. |

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd realworld-atm-oop
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```
   *(Replace `main.py` with your Python filename if named differently).*

---

## 🖥️ Menu Preview

```text
=== National Bank system ===
1. Open New Account
2. Deposit Money
3. Withdraw Money
4. Transfer Money
5. View Bank Statement
6. Apply Savings Interest
7. Exit
```

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Standard Library:** `datetime`
- **Concepts:** Classes & Objects, Inheritance (`super()`), Encapsulation, Type Hints, Exception Handling

---

## 👨‍💻 Author

**Muhammad Mursaleen**  
BS Artificial Intelligence Student | Python Backend Learner  
GitHub: [@MuhammadMursaleen-dev](https://github.com)
