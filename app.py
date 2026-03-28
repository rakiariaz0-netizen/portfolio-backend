from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

# 🔹 Database setup
DB_NAME = "contacts.db"

def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
        print("Database created successfully!")

init_db()

# 🔹 Test route
@app.route('/')
def home():
    return "Backend is running! Use /contact to POST messages."

# 🔹 Contact form POST route
@app.route('/contact', methods=['POST'])
def contact():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')

    if not name or not email or not message:
        return jsonify({"message": "All fields are required!"}), 400

    # Save to SQLite database
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)", (name, email, message))
    conn.commit()
    conn.close()

    print("New message saved:", name, email, message)
    return jsonify({"message": "Message received and saved successfully!"})

if __name__ == '__main__':
    app.run(debug=True)