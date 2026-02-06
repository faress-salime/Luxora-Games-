"""
Luxora Apps - Flask Backend
Main application file
Based on Luxora Games backend
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
import sqlite3

# Flask app
app = Flask(__name__)

# SECURITY: load SECRET_KEY from environment for production. Do NOT rely on a
# generated key at import time because it will change on every restart and
# invalidate sessions. For local development set SECRET_KEY in a .env file.
app.secret_key = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-me'
CORS(app)

# Database configuration
DB_PATH = os.path.join(os.path.dirname(__file__), 'luxora_users.db')

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            country TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

def hash_password(password):
    """Hash password using Werkzeug's generate_password_hash (secure).

    This wraps werkzeug.security.generate_password_hash so call sites in this
    file don't need to be changed elsewhere.
    """
    return generate_password_hash(password)


def verify_password(password, password_hash):
    """Verify password against hash using Werkzeug's check_password_hash."""
    return check_password_hash(password_hash, password)

def get_user_by_email(email):
    """Get user by email"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE email = ?', (email.lower(),))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_user_by_id(user_id):
    """Get user by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def create_user(first_name, last_name, age, gender, country, email, password):
    """Create a new user"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    now = datetime.utcnow().isoformat()
    password_hash = hash_password(password)
    
    cursor.execute('''
        INSERT INTO users (first_name, last_name, age, gender, country, email, password_hash, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (first_name, last_name, age, gender, country, email.lower(), password_hash, now, now))
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return user_id

# Routes

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/our_apps')
def our_apps():
    """Our Apps page"""
    return render_template('our_apps.html')

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')

@app.route('/support')
def support():
    """Support page"""
    return render_template('support.html')

@app.route('/signup')
def signup_page():
    """Signup page"""
    return render_template('signup.html')

@app.route('/login')
def login_page():
    """Login page"""
    return render_template('login.html')

# API Routes

@app.route('/api/auth/signup', methods=['POST'])
def api_signup():
    """API: Register a new user"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['firstName', 'lastName', 'age', 'gender', 'country', 'email', 'password', 'confirmPassword']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'success': False, 'message': f'{field} is required'}), 400
    
    # Validate age
    if data['age'] < 13:
        return jsonify({'success': False, 'message': 'You must be at least 13 years old'}), 400
    
    # Validate password match
    if data['password'] != data['confirmPassword']:
        return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
    
    # Validate password length
    if len(data['password']) < 8:
        return jsonify({'success': False, 'message': 'Password must be at least 8 characters'}), 400
    
    # Check if email exists
    if get_user_by_email(data['email']):
        return jsonify({'success': False, 'message': 'An account with this email already exists'}), 400
    
    # Create user
    try:
        user_id = create_user(
            data['firstName'],
            data['lastName'],
            data['age'],
            data['gender'],
            data['country'],
            data['email'],
            data['password']
        )
        
        # Create session
        session['user_id'] = user_id
        session['email'] = data['email'].lower()
        session['first_name'] = data['firstName']
        
        return jsonify({
            'success': True,
            'message': 'Account created successfully',
            'user': {
                'id': user_id,
                'email': data['email'].lower(),
                'firstName': data['firstName']
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'message': 'An error occurred. Please try again.'}), 500

@app.route('/api/auth/login', methods=['POST'])
def api_login():
    """API: Login user"""
    data = request.get_json()
    
    # Validate required fields
    if not data.get('email') or not data.get('password'):
        return jsonify({'success': False, 'message': 'Email and password are required'}), 400
    
    # Get user
    user = get_user_by_email(data['email'])
    
    if not user:
        return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
    
    # Verify password
    if not verify_password(data['password'], user['password_hash']):
        return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
    
    # Create session
    session['user_id'] = user['id']
    session['email'] = user['email']
    session['first_name'] = user['first_name']
    
    return jsonify({
        'success': True,
        'message': 'Login successful',
        'user': {
            'id': user['id'],
            'email': user['email'],
            'firstName': user['first_name']
        }
    })

@app.route('/api/auth/logout', methods=['POST'])
def api_logout():
    """API: Logout user"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/auth/status', methods=['GET'])
def api_auth_status():
    """API: Check authentication status"""
    if 'user_id' in session:
        return jsonify({
            'logged_in': True,
            'user': {
                'id': session['user_id'],
                'email': session['email'],
                'firstName': session['first_name']
            }
        })
    return jsonify({'logged_in': False})

@app.route('/api/auth/user', methods=['GET'])
def api_get_user():
    """API: Get current user data"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    user = get_user_by_id(session['user_id'])
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    # Remove password hash from response
    del user['password_hash']
    
    return jsonify({'success': True, 'user': user})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
