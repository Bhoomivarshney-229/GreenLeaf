# GreenLeaf Grocers - Inventory & Sales Management System

A web app to manage products, stock, billing, suppliers and sales reports.

## Features
- Login with roles - Admin / Cashier
- Add, Edit, Delete, Search Products
- Billing with automatic stock deduction
- Low Stock & Expiry Alerts (15 days)
- Suppliers Management
- Reports with Charts - Stock, Daily & Monthly Sales
- CSV Export, Seed Data (50+ products, 500+ sales)
- 10 Unit Tests - All Passing

## How to Run
1. `pip install -r requirements.txt`
2. `python seed_data.py`
3. `python app.py`
4. Open `http://127.0.0.1:5000`
5. Login - admin / admin123

## Tech Used
Python, Flask, SQLite, HTML, Jinja, Chart.js

## Tests
Run `python test_app.py` - 10 tests passed