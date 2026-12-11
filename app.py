from flask import Flask, render_template, request, redirect, session
import sqlite3
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = 'greenleaf123'

def get_db():
    conn = sqlite3.connect('greenleaf.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
        conn.close()
        if user and check_password_hash(user['password_hash'], password):
            session['user'] = user['username']
            session['role'] = user['role']
            return redirect('/dashboard')
        else:
            return "Galat username ya password! <a href='/login'>Wapas jao</a>"
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    search = request.args.get('search', '')
    conn = get_db()
    if search:
        products = conn.execute("SELECT * FROM products WHERE name LIKE ? OR category LIKE ?", ('%'+search+'%', '%'+search+'%')).fetchall()
    else:
            products = conn.execute("SELECT * FROM products").fetchall()
    from datetime import datetime, timedelta
    today = datetime.now().date()
    soon = today + timedelta(days=15)
    expiry_soon = []
    for p in products:
        try:
            exp = datetime.strptime(p['expiry_date'], '%Y-%m-%d').date()
            if today <= exp <= soon:
                expiry_soon.append(p)
        except:
            pass
    conn.close()
    return render_template('dashboard.html', products=products, expiry_soon=expiry_soon) 

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = float(request.form['price'])
        stock = int(request.form['stock'])
        reorder = int(request.form['reorder'])
        expiry = request.form['expiry']
        conn = get_db()
        conn.execute("INSERT INTO products (name, category, unit_price, stock_qty, reorder_level, expiry_date) VALUES (?,?,?,?,?,?)", (name, category, price, stock, reorder, expiry))
        conn.commit()
        conn.close()
        return redirect('/dashboard')
    return render_template('add_product.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    conn = get_db()
    p = conn.execute("SELECT * FROM products WHERE product_id=?", (id,)).fetchone()
    if request.method == 'POST':
        conn.execute("UPDATE products SET name=?, category=?, unit_price=?, stock_qty=?, reorder_level=?, expiry_date=? WHERE product_id=?",
        (request.form['name'], request.form['category'], float(request.form['price']), int(request.form['stock']), int(request.form['reorder']), request.form['expiry'], id))
        conn.commit()
        conn.close()
        return redirect('/dashboard')
    conn.close()
    return render_template('edit_product.html', p=p)

@app.route('/delete/<int:id>')
def delete_product(id):
    conn = get_db()
    conn.execute("DELETE FROM products WHERE product_id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/dashboard')

@app.route('/billing', methods=['GET','POST'])
def billing():
    conn = get_db()
    products = conn.execute("SELECT * FROM products").fetchall()
    bill = None
    if request.method == 'POST':
        pid = request.form['product_id']
        qty = int(request.form['quantity'])
        discount = int(request.form['discount'] or 0)
        p = conn.execute("SELECT * FROM products WHERE product_id=?", (pid,)).fetchone()
        if qty > p['stock_qty']:
            conn.close()
            return "Stock kam hai! Itna stock nahi hai."
        total = p['unit_price'] * qty
        discount_amt = total * discount / 100
        final = total - discount_amt
        conn.execute("UPDATE products SET stock_qty = stock_qty - ? WHERE product_id=?", (qty, pid))
        conn.commit()
        bill = {'name': p['name'], 'qty': qty, 'price': p['unit_price'], 'total': total, 'discount': discount, 'discount_amt': discount_amt, 'final': final}
    conn.close()
    return render_template('billing.html', products=products, bill=bill)

@app.route('/reports')
def reports():
    conn = get_db()
    products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()

    # Simple data for charts
    labels = [p['name'] for p in products]
    stocks = [p['stock_qty'] for p in products]
    prices = [p['unit_price'] for p in products]

    return render_template('reports.html', labels=labels, stocks=stocks, prices=prices)

@app.route('/export_csv')
def export_csv():
    import csv
    from flask import Response
    conn = get_db()
    products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()

    def generate():
        yield 'id,name,price,stock\n'
        for p in products:
            yield f"{p['product_id']},{p['name']},{p['unit_price']},{p['stock_qty']}\n"
    return Response(generate(), mimetype='text/csv', headers={'Content-Disposition': 'attachment; filename=products.csv'})

@app.route('/suppliers')
def suppliers():
    conn = get_db()
    sup = conn.execute("SELECT * FROM suppliers").fetchall()
    conn.close()
    return render_template('suppliers.html', suppliers=sup)

@app.route('/add_supplier', methods=['GET','POST'])
def add_supplier():
    if request.method == 'POST':
        conn = get_db()
        conn.execute("INSERT INTO suppliers (name, phone, email) VALUES (?,?,?)",
                     (request.form['name'], request.form['phone'], request.form['email']))
        conn.commit()
        conn.close()
        return redirect('/suppliers')
    return render_template('add_supplier.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)