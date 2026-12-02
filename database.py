
import sqlite3

DB_NAME = "database/expenses.db"


def create_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            expense_date DATE NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(amount, category, description, expense_date):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (amount, category, description, expense_date)
        VALUES (?, ?, ?, ?)
    """, (amount, category, description, expense_date))

    conn.commit()
    conn.close()


def get_all_expenses():
    conn = create_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC")

    data = cursor.fetchall()

    conn.close()

    return data
