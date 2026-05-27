from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database table
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            contact TEXT,
            camp TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Camps page
@app.route('/camps')
def camps():
    return render_template('camps.html')

# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')

# Register page
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        contact = request.form['contact']
        camp = request.form['camp']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO registrations(name, age, contact, camp)
            VALUES (?, ?, ?, ?)
        ''', (name, age, contact, camp))

        conn.commit()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')

# Admin page
@app.route('/admin')
def admin():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM registrations")
    data = cursor.fetchall()

    conn.close()

    return render_template('admin.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)