import sqlite3

conn = sqlite3.connect('data.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS transactions(amount REAL)')
conn.commit()

def add_inc(amount):
    c.execute("INSERT INTO transactions (amount) VALUES (?)",(amount,))
    conn.commit()

def add_exp(amount):
    c.execute("INSERT INTO transactions (amount) VALUES (?)",(-amount,))
    conn.commit()

def get_tot_inc():
    c.execute("SELECT SUM(amount) FROM transactions WHERE amount > 0")
    result = c.fetchone()[0]
    return result or 0

def get_tot_exp():
    c.execute("SELECT SUM(amount) FROM transactions WHERE amount < 0")
    result = c.fetchone()[0]
    return -result or 0

def get_balance():
    c.execute("SELECT SUM(amount) FROM transactions")
    result = c.fetchone()[0]
    return result or 0

