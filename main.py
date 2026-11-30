import csv
from datetime import datetime
import os

FIELDNAMES = ["ID", "Date", "Type", "Category", "Amount", "Description"]

def initialize_csv():

    if not os.path.exists("expenses.csv") or os.path.getsize("expenses.csv") == 0:
        with open("expenses.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()

def generate_transaction_id():

    ids = []

    try:
        with open("expenses.csv", "r", newline="") as file:

            reader = csv.reader(file)

            next(reader, None)

            for row in reader:
                ids.append(int(row[0]))

        if ids:
            return max(ids) + 1
        else:
            return 100

    except FileNotFoundError:
        return 100

def add_income():

    print("\n===== ADD INCOME =====")


    while True:
        category = input("Enter income category: ").strip()
        
        try:
            amount = float(input("Enter income amount: "))
            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


    description = input("Enter description: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")
    initialize_csv()
    transaction_id = generate_transaction_id()

    with open("expenses.csv", "a", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        transaction = {
        "ID": transaction_id,
        "Date": date,
        "Type": "Income",
        "Category": category,
        "Amount": amount,
        "Description": description
        }

        writer.writerow(transaction)
    print("\nIncome added successfully!")

def add_expense():
    print("\n===== ADD EXPENSE =====")
    category = input("Enter expense category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    description = input("Enter expense description: ").strip()
    if not description:
            print("Description cannot be empty.")
            return
         
    while True:

        try:
            amount = float(input("Enter expense amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    ex_id = generate_transaction_id()
    date = datetime.now().strftime("%Y-%m-%d")
    transaction = {
    "ID": ex_id,
    "Date": date,
    "Type": "Expense",
    "Category": category,
    "Amount": amount,
    "Description": description
    }
    file_exists = os.path.exists("expenses.csv")

    with open("expenses.csv", "a", newline="") as file:
        fieldnames = ["ID","Date", "Type", "Category", "Amount", "Description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(transaction)
    print("Expense added successfully!")

def view_transactions():
    
    try:
        print("\n===== ALL TRANSACTIONS =====")

        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)

            print("-" * 85)
            print(f"{'ID':<5} {'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<12} {'Description'}")
            print("-" * 85)
            found = False
            for row in reader:
                found = True
                print(
                    f"{row['ID']:<5} "
                    f"{row['Date']:<12} "
                    f"{row['Type']:<10} "
                    f"{row['Category']:<15} "
                    f"{row['Amount']:<12} "
                    f"{row['Description']}"
                    )
            print("-" * 85)
            if not found:
                print("No transactions available.")
    except FileNotFoundError:
        print("No transactions found. The CSV file does not exist.")

def search_transactions():

    print("\n===== SEARCH TRANSACTIONS =====")
    try:
        search_id = input("Enter Transaction ID: ").strip()
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            print("-" * 85)
            print(f"{'ID':<5} {'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<12} {'Description'}")
            print("-" * 85)
            found = False
            for row in reader:
                if row["ID"] == search_id:
                    found = True
                    print(
                        f"{row['ID']:<5} "
                        f"{row['Date']:<12} "
                        f"{row['Type']:<10} "
                        f"{row['Category']:<15} "
                        f"{row['Amount']:<12} "
                        f"{row['Description']}"
                        )
            print("-" * 85)
            if not found:
                print("Transaction ID not found.")
    except FileNotFoundError:
            print("No transactions found. The CSV file does not exist.")

def delete_transaction():
    try:
        print("\n===== DELETE TRANSACTION =====")
        delete_id = input("Enter Transaction ID to delete: ").strip()
        transactions = []
        fieldnames = ["ID", "Date", "Type", "Category", "Amount", "Description"]

        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            found = False
            for row in reader:
                if row["ID"] == delete_id:
                    found = True
                else:
                    transactions.append(row)
            if not found:
                print("Transaction ID not found.")
                return
        with open("expenses.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(transactions)
        print("Transaction deleted successfully!")
    except FileNotFoundError:
        print("Expense file not found.")

def update_transaction():

    try:
        print("\n===== UPDATE TRANSACTION =====")
        update_id = input("Enter Transaction ID to update: ").strip()
        transactions = []
        fieldnames = ["ID", "Date", "Type", "Category", "Amount", "Description"]
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            found = False
            for row in reader:
                if row["ID"] == update_id:
                    found = True
                    update_list = ["1. Amount","2. Type","3. Category","4. Description", "5. Save and Exit"]
                    while True:
                        print("Select what do you want to Update.")
                        for i in update_list:
                            print(i)
                        choice = input("Enter your choice: ").strip()
                        if choice =="1":
                            try:
                                new_amount = float(input("Enter new amount: ").strip())

                                if new_amount <= 0:
                                    print("Amount must be greater than zero.")
                                    continue
                                row["Amount"] = str(new_amount)
                            except ValueError:
                                print("Please enter a valid number.")
                                continue
                        elif choice == "2":
                            type_list = ["1. Income", "2. Expense"]
                            print("Select Transaction Type.")
                            for i in type_list:
                                print(i)
                            type_choice = input("Enter your selection: ")
                            if type_choice == "1":
                                row["Type"] = "Income"
                            elif type_choice == "2":
                                row["Type"] = "Expense"
                            else:
                                print("Invalid option!")
                                continue
                        elif choice == "3":
                            new_category = input("Enter new category: ").strip()
                            if not new_category:
                                print("Category cannot be empty.")
                                continue
                            row["Category"] = new_category
                        elif choice =="4":
                            new_desc = input("Enter the New Description: ").strip()
                            if not new_desc:
                                print("Description cannot be empty.")
                                continue
                            row["Description"] = new_desc
                        elif choice == "5":
                            break
                        else:
                            print("Invalid option!")
                transactions.append(row)
            if not found:
                print("Transaction ID not found.")
                return
        with open("expenses.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(transactions)
        print("Transaction updated successfully!")
    except FileNotFoundError:
        print("Expense file not found.")

def monthly_summary():

    print("\n===== MONTHLY SUMMARY =====")

    total_income = 0
    total_expense = 0
    month = input("Enter month (MM): ").strip()
    if not month.isdigit() or not 1 <= int(month) <= 12:
        print("Invalid month! Please enter a month between 01 and 12.")
        return
    month = month.zfill(2)
    year = input("Enter year (YYYY): ").strip()
    if not year.isdigit() or len(year) != 4:
        print("Invalid year! Please enter a four-digit year.")
        return

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            found = False
            for row in reader:
                if row["Date"][0:4] == year and row["Date"][5:7] == month:
                    found = True
                    amount = float(row["Amount"])
                    if row["Type"] == "Income":
                        total_income += amount

                    elif row["Type"] == "Expense":
                        total_expense += amount
            balance = total_income - total_expense
            if found:
                print(f"Total Income: ₹{total_income:.2f}")
                print(f"Total Expense: ₹{total_expense:.2f}")
                print(f"Balance: ₹{balance:.2f}")
            else:
                print("No transactions found for this month.")
    except FileNotFoundError:
        print("Expense file not found.")
        return

def category_summary():

    
    category_totals = {}
    total_expense = 0
    month = input("Enter month (MM): ").strip()
    if not month.isdigit() or not 1 <= int(month) <= 12:
        print("Invalid month! Please enter a month between 01 and 12.")
        return
    month = month.zfill(2)
    year = input("Enter year (YYYY): ").strip()
    if not year.isdigit() or len(year) != 4:
        print("Invalid year! Please enter a four-digit year.")
        return
    print("-" * 85)
    print("===== CATEGORY SUMMARY =====")
    print("-" * 85)
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            found = False
            for row in reader:
                if row["Date"][0:4] == year and row["Date"][5:7] == month:
                    found = True
                    if row["Type"] == "Expense":
                        category = row["Category"]
                        amount = float(row["Amount"])
                        if category in category_totals:
                            category_totals[category] += amount
                        else:
                            category_totals[category] = amount
                        total_expense += amount
                                
        if not found:
            print("No transactions found for this month.")
        elif not category_totals:
            print("No expense transactions found for this month.")

        else:
            for key, value in category_totals.items():
                print(f"{key:<20}: ₹{value:.2f}")

            print("-" * 85)
            print(f"Total Expenses: ₹{total_expense:.2f}")
    except FileNotFoundError:
        print("Expense file not found.")
        return
    

def main_menu():
    MENU = ["1. Add Income", 
            "2. Add Expense", 
            "3. View Transactions", 
            "4. Search Transactions",
            "5. Update Transactions", 
            "6. Monthly Summary", 
            "7. Category Summary", 
            "8. Delete Transaction", 
            "9. Exit"
            ]
    print("===== PERSONAL EXPENSE TRACKER =====")
    for i in MENU:
        print(i)

while True:
    main_menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_transactions()

    elif choice == "4":
        search_transactions()
    elif choice =="5":
        update_transaction()

    elif choice == "6":
        monthly_summary()

    elif choice == "7":
        category_summary()

    elif choice == "8":
        delete_transaction()

    elif choice == "9":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")