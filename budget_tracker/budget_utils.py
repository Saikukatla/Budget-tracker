import csv
import os

FILE = 'data/transactions.csv'

def add_transaction(t_type, amount, description):
    with open(FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([t_type, amount, description])

def load_transactions():
    if not os.path.exists(FILE):
        return []
    with open(FILE, 'r') as file:
        reader = csv.reader(file)
        return list(reader)

def get_summary():
    income = expense = 0
    for t in load_transactions():
        if t[0] == 'Income':
            income += float(t[1])
        else:
            expense += float(t[1])
    balance = income - expense
    return income, expense, balance

def reset_transactions():
    open(FILE, 'w').close()

def restore_sample():
    with open(FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Income', '1000', 'Freelancing'])
        writer.writerow(['Expense', '300', 'Groceries'])
