"""
SecureBank Login Portal - Flask Application

WARNING: This application contains INTENTIONALLY VULNERABLE code for educational purposes.
It demonstrates SQL Injection vulnerability and its fix.

Usage:
    Vulnerable mode (default): python app.py
    Secure mode: python app.py --secure

DO NOT deploy this application to any public server!
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
import sys

from database import init_database, check_credentials_vulnerable, check_credentials_secure

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Configuration: Set to True to use secure authentication
# Set via command line: python app.py --secure
SECURE_MODE = '--secure' in sys.argv


@app.route('/')
def index():
    """Redirect to login page."""
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login."""
    error = None
    
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        print(f"\n{'='*60}")
        print(f"[LOGIN ATTEMPT]")
        print(f"  Username: {username}")
        print(f"  Password: {password}")
        print(f"  Mode: {'SECURE' if SECURE_MODE else 'VULNERABLE'}")
        print(f"{'='*60}")
        
        # Use appropriate authentication method based on mode
        if SECURE_MODE:
            user = check_credentials_secure(username, password)
        else:
            user = check_credentials_vulnerable(username, password)
        
        if user:
            # Successful login
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['full_name'] = user['full_name']
            session['balance'] = user['balance']
            
            print(f"[SUCCESS] User '{user['username']}' logged in!")
            flash(f"Welcome back, {user['full_name']}!", 'success')
            return redirect(url_for('dashboard'))
        else:
            print(f"[FAILED] Invalid credentials")
            error = "Invalid username or password"
    
    return render_template('login.html', error=error, secure_mode=SECURE_MODE)


@app.route('/dashboard')
def dashboard():
    """Display user dashboard."""
    if 'user_id' not in session:
        flash('Please login to access the dashboard.', 'warning')
        return redirect(url_for('login'))
    
    return render_template('dashboard.html', 
                          username=session.get('username'),
                          full_name=session.get('full_name'),
                          balance=session.get('balance'),
                          secure_mode=SECURE_MODE)


@app.route('/logout')
def logout():
    """Log out the current user."""
    username = session.get('username', 'Unknown')
    session.clear()
    print(f"[LOGOUT] User '{username}' logged out")
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors."""
    return render_template('login.html', error="Page not found"), 404


if __name__ == '__main__':
    print("\n" + "="*60)
    print("  SecureBank Login Portal")
    print("  EDUCATIONAL VULNERABILITY DEMONSTRATION")
    print("="*60)
    
    if SECURE_MODE:
        print("\n[*] Running in SECURE mode (SQL Injection protected)")
        print("[*] Parameterized queries are enabled")
    else:
        print("\n[!] WARNING: Running in VULNERABLE mode!")
        print("[!] SQL Injection attacks are possible!")
        print("[!] Use --secure flag for protected mode")
    
    print("\n[*] Initializing database...")
    init_database()
    
    print("\n[*] Starting server on http://localhost:5000")
    print("[*] Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
