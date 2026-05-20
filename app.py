from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB = 'pharmacy.db'

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS medicines (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT    NOT NULL,
            category TEXT    NOT NULL,
            quantity INTEGER NOT NULL,
            expiry   TEXT    NOT NULL,
            branch   TEXT    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT * FROM medicines ORDER BY id DESC')
    medicines = c.fetchall()
    low_stock = sum(1 for m in medicines if m[3] < 20)
    conn.close()
    return render_template('index.html', medicines=medicines, low_stock=low_stock)

@app.route('/add', methods=['POST'])
def add():
    name     = request.form['name']
    category = request.form['category']
    quantity = int(request.form['quantity'])
    expiry   = request.form['expiry']
    branch   = request.form['branch']
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('INSERT INTO medicines (name, category, quantity, expiry, branch) VALUES (?,?,?,?,?)',
              (name, category, quantity, expiry, branch))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('DELETE FROM medicines WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    print("Pharmacy Inventory System running at http://127.0.0.1:5000")
    app.run(debug=True)
