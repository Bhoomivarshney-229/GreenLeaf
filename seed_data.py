import sqlite3, random
from datetime import date, timedelta
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('greenleaf.db')
cursor = conn.cursor()

# Pehle purana data saaf karo taaki double na ho
cursor.execute("DELETE FROM products")
cursor.execute("DELETE FROM users")
cursor.execute("DELETE FROM suppliers")

# 1. Users - Login ke liye
users = [
    ('admin', generate_password_hash('admin123'), 'admin'),
    ('cashier', generate_password_hash('cashier123'), 'cashier'),
]
cursor.executemany("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", users)

# 2. Suppliers
suppliers = [
    ('Sharma Traders', '9876543210', 'sharma@gmail.com'),
    ('Gupta Wholesale', '9876543211', 'gupta@gmail.com'),
    ('Fresh Farms', '9876543212', 'fresh@gmail.com'),
]
cursor.executemany("INSERT INTO suppliers (name, phone, email) VALUES (?, ?, ?)", suppliers)

# 3. 50 Products - asli samaan
products_list = [
    ('Aata 5kg', 'Grocery', 220), ('Chawal Basmati 5kg', 'Grocery', 450),
    ('Daal Arhar 1kg', 'Grocery', 180), ('Chai Patti 500g', 'Grocery', 240),
    ('Cheeni 1kg', 'Grocery', 45), ('Namak 1kg', 'Grocery', 28),
    ('Haldi 200g', 'Spices', 85), ('Mirchi Powder 200g', 'Spices', 95),
    ('Jeera 200g', 'Spices', 140), ('Dhaniya Powder 200g', 'Spices', 75),
    ('Maggi 12 Pack', 'Snacks', 144), ('Biscuit Parle-G', 'Snacks', 30),
    ('Chips Lays 150g', 'Snacks', 50), ('Cold Drink 1L', 'Beverages', 70),
    ('Doodh 1L', 'Dairy', 58), ('Paneer 200g', 'Dairy', 90),
    ('Dahi 500g', 'Dairy', 45), ('Butter 100g', 'Dairy', 55),
    ('Anda 12pcs', 'Dairy', 84), ('Sabun Lux', 'Personal Care', 55),
    ('Shampoo 200ml', 'Personal Care', 180), ('Toothpaste 150g', 'Personal Care', 120),
    ('Chawal Normal 5kg', 'Grocery', 280), ('Atta 10kg', 'Grocery', 420),
    ('Moong Daal 1kg', 'Grocery', 150), ('Chana Daal 1kg', 'Grocery', 85),
    ('Rajma 1kg', 'Grocery', 160), ('Besan 1kg', 'Grocery', 75),
    ('Suji 1kg', 'Grocery', 55), ('Poha 1kg', 'Grocery', 60),
    ('Oil Mustard 1L', 'Grocery', 180), ('Oil Sunflower 1L', 'Grocery', 165),
    ('Ghee 500ml', 'Dairy', 320), ('Milk Powder 500g', 'Dairy', 240),
    ('Coffee 100g', 'Beverages', 210), ('Green Tea 100g', 'Beverages', 180),
    ('Juice Mango 1L', 'Beverages', 110), ('Water Bottle 1L', 'Beverages', 20),
    ('Chocolate 150g', 'Snacks', 120), ('Namkeen 500g', 'Snacks', 90),
    ('Papad 200g', 'Snacks', 45), ('Pickle Mango 500g', 'Grocery', 140),
    ('Honey 500g', 'Grocery', 220), ('Ketchup 500g', 'Grocery', 110),
    ('Noodles 4 Pack', 'Snacks', 48), ('Oats 500g', 'Grocery', 140),
    ('Cornflakes 500g', 'Grocery', 180), ('Face Wash 150ml', 'Personal Care', 150),
    ('Detergent 1kg', 'Personal Care', 130),
]

for name, category, price in products_list:
    stock = random.randint(20, 100)
    reorder = 15
    expiry = str(date.today() + timedelta(days=random.randint(30, 300)))
    cursor.execute("INSERT INTO products (name, category, unit_price, stock_qty, reorder_level, expiry_date) VALUES (?, ?, ?, ?, ?, ?)",
                   (name, category, price, stock, reorder, expiry))

conn.commit()
conn.close()
print("50 products + admin/cashier are created!")