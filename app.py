from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import hashlib

app = Flask(__name__)
CORS(app)

# ── Create DB and table ──────────────────────────────────────────
def init_db():
    conn = sqlite3.connect('users.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            email    TEXT UNIQUE NOT NULL,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def hash_pw(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ── Serve HTML pages ─────────────────────────────────────────────
@app.route('/')
def home():
    return send_from_directory('templates', 'login.html')

@app.route('/<path:filename>')
def pages(filename):
    return send_from_directory('templates', filename)

# ── Register ─────────────────────────────────────────────────────
@app.route('/api/register', methods=['POST'])
def register():
    data     = request.get_json()
    email    = data.get('email', '').strip().lower()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    if not email or not username or not password:
        return jsonify({'success': False, 'message': 'Please fill all fields.'})

    try:
        conn = sqlite3.connect('users.db')
        conn.execute('INSERT INTO users (email, username, password) VALUES (?, ?, ?)',
                     (email, username, hash_pw(password)))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Registered! You can now login.'})
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'message': 'Email already registered.'})

# ── Login ─────────────────────────────────────────────────────────
@app.route('/api/login', methods=['POST'])
def login():
    data     = request.get_json()
    email    = data.get('email', '').strip().lower()
    password = data.get('password', '').strip()

    conn = sqlite3.connect('users.db')
    user = conn.execute('SELECT * FROM users WHERE email=? AND password=?',
                        (email, hash_pw(password))).fetchone()
    conn.close()

    if user:
        return jsonify({'success': True, 'email': user[1], 'username': user[2]})
    return jsonify({'success': False, 'message': 'Wrong email or password.'})

if __name__ == '__main__':
    init_db()
    print("DB ready -> users.db")
    print("Open -> http://127.0.0.1:5000")
    app.run(debug=True)