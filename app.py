from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
# this is the trigger for jenkin
app = Flask(__name__)
DB_FILE = 'expenses.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, amount REAL NOT NULL)')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT * FROM expenses')
    expenses = c.fetchall()
    
    c.execute('SELECT SUM(amount) FROM expenses')
    total = c.fetchone()[0] or 0.0
    conn.close()
    
    return render_template('index.html', expenses=expenses, total=total)

@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    amount = request.form.get('amount')
    
    if title and amount:
        try:
            amount_val = float(amount)
            conn = sqlite3.connect(DB_FILE)
            c = conn.cursor()
            c.execute('INSERT INTO expenses (title, amount) VALUES (?, ?)', (title, amount_val))
            conn.commit()
            conn.close()
        except ValueError:
            pass
            
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
