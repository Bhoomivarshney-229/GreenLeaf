import sqlite3

conn = sqlite3.connect('greenleaf.db')
cursor = conn.cursor()

# 1. users table - login ke liye
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL
)
''')

# 2. products table - samaan ke liye
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT,
    unit_price REAL NOT NULL,
    stock_qty INTEGER NOT NULL,
    reorder_level INTEGER DEFAULT 10,
    expiry_date TEXT
)
''')

# 3. suppliers table
cursor.execute('''
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT,
    email TEXT
)
''')

# 4. sales table - ek bill ka head
cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY,
    sale_date TEXT NOT NULL,
    sale_time TEXT,
    user_id INTEGER,
    total_amount REAL NOT NULL
)
''')

# 5. sale_items table - bill ke andar ka samaan
cursor.execute('''
CREATE TABLE IF NOT EXISTS sale_items (
    sale_item_id INTEGER PRIMARY KEY,
    sale_id INTEGER,
    product_id INTEGER,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
''')
# 6. suppliers table - supplier ka naam, phone, email
cursor.execute('''
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT,
    email TEXT
)
''')

conn.commit()
conn.close()
print("all 5 tables are created!!")