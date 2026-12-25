import sqlite3
import os
import sys

sys.path.append(os.path.dirname(os.getcwd()))

conn = sqlite3.connect("SalesDB/sales.db")

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS sales ( id INTEGER PRIMARY KEY AUTOINCREMENT, product_name TEXT, quantity INTEGER, price REAL, sale_date TEXT)''')