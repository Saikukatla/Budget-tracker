from flask import Flask, render_template, request, redirect, url_for
import csv
import os
from budget_utils import add_transaction, load_transactions, get_summary, reset_transactions, restore_sample

app = Flask(__name__)
DATA_FILE = 'data/transactions.csv'

def fetch_today_gold():
    # Static example rate from GoodReturns
    return "₹10,048 per g (24K, Source: GoodReturns)"

@app.route('/')
@app.route('/page/<int:page>')
def index(page=1):
    per_page = 5
    transactions = load_transactions()
    total_pages = (len(transactions) + per_page - 1) // per_page
    start = (page - 1) * per_page
    end = start + per_page
    gold_rate = fetch_today_gold()
    return render_template('index.html',
                           transactions=transactions[start:end],
                           gold_rate=gold_rate,
                           stock_index='₹74,342 (NIFTY 50)',
                           page=page,
                           total_pages=total_pages)

@app.route('/add', methods=['POST'])
def add():
    t_type = request.form['type']
    amount = request.form['amount']
    desc = request.form['description']
    add_transaction(t_type, amount, desc)
    return redirect(url_for('index'))

@app.route('/summary')
def summary():
    income, expense, balance = get_summary()
    return render_template('summary.html', income=income, expense=expense, balance=balance)

@app.route('/reset')
def reset():
    reset_transactions()
    return redirect(url_for('index'))

@app.route('/restore')
def restore():
    restore_sample()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
