
# Personal Expense Tracker 💰

A simple, menu-driven Personal Expense Tracker built using Python. This application helps users manage their daily finances by recording income and expenses, tracking transactions, and generating financial summaries.

The project uses CSV file handling to store transaction records permanently.

## 🚀 Features

- **Add Income:** Record income with category, amount, and description.
- **Add Expense:** Track daily expenses with relevant details.
- **View Transactions:** Display all recorded transactions in a formatted table.
- **Search Transactions:** Find a transaction using its unique ID.
- **Update Transactions:** Modify transaction amount, type, category, or description.
- **Monthly Summary:** Calculate total income, expenses, and balance for a selected month.
- **Category Summary:** Analyze expenses based on different categories.
- **Delete Transactions:** Remove unwanted transaction records.
- **Automatic Transaction ID:** Generate unique transaction IDs automatically.
- **Data Persistence:** Store transaction records in a CSV file.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- OS Module
- Datetime Module

## 📂 Project Structure

PersonalExpenseTracker/
│
├── main.py
├── expenses.csv
└── README.md

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/PersonalExpenseTracker.git
```

### 2. Navigate to the Project Directory

```bash
cd PersonalExpenseTracker
```

### 3. Run the Application

```bash
python main.py
```

No external Python libraries are required.

## 📋 Application Menu

The application provides the following options:

1. Add Income
2. Add Expense
3. View Transactions
4. Search Transactions
5. Update Transactions
6. Monthly Summary
7. Category Summary
8. Delete Transaction
9. Exit

## 💾 Data Storage

All transaction records are stored in `expenses.csv`.

The CSV file contains the following fields:

| Field | Description |
|---|---|
| ID | Unique transaction ID |
| Date | Transaction date |
| Type | Income or Expense |
| Category | Transaction category |
| Amount | Transaction amount |
| Description | Transaction details |

## 🎯 Learning Objectives

This project was developed to strengthen practical Python programming skills, including:

- Functions and modular programming
- Loops and conditional statements
- Lists and dictionaries
- File handling
- CSV data management
- Exception handling
- Data validation
- Working with Python standard library modules

## 🔮 Future Improvements

- Add a graphical user interface (GUI).
- Implement data visualization using charts.
- Add date-range transaction filtering.
- Export monthly reports to PDF or Excel.
- Introduce password-based authentication.
- Add budget limits and spending alerts.

## 👨‍💻 Author

**Sumit Kisku**
