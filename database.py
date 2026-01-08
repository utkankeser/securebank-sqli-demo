"""
SecureBank Database Module
Contains database initialization and query functions.

WARNING: This file contains INTENTIONALLY VULNERABLE code for educational purposes.
The vulnerable functions demonstrate SQL Injection vulnerabilities.
"""

import sqlite3
import hashlib
import os

DATABASE_PATH = 'securebank.db'


def get_db_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """Initialize the database with sample users."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL,
            balance REAL DEFAULT 0.0
        )
    ''')
    
    # Check if users already exist
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        # Insert sample users (passwords are stored as plain text for demo purposes)
        # In a real application, passwords should be properly hashed
        sample_users = [
            ('admin', 'admin123', 'System Administrator', 50000.00),
            ('john_doe', 'password123', 'John Doe', 15750.50),
            ('jane_smith', 'securepass', 'Jane Smith', 32400.75),
            ('bob_wilson', 'bob2024', 'Bob Wilson', 8900.25),
        ]
        
        cursor.executemany('''
            INSERT INTO users (username, password, full_name, balance)
            VALUES (?, ?, ?, ?)
        ''', sample_users)
        
        print("[+] Database initialized with sample users:")
        for user in sample_users:
            print(f"    - {user[0]} / {user[1]}")
    
    conn.commit()
    conn.close()


# ============================================================================
# VULNERABLE FUNCTIONS - FOR EDUCATIONAL PURPOSES ONLY
# ============================================================================

def check_credentials_vulnerable(username, password):
    """
    VULNERABLE: This function uses string concatenation to build SQL queries.
    This allows SQL Injection attacks!
    
    Attack Example:
        Username: admin' --
        Password: anything
        
    This bypasses authentication because the query becomes:
        SELECT * FROM users WHERE username = 'admin' --' AND password = 'anything'
    
    The -- comments out the password check!
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # VULNERABLE: String concatenation - DO NOT USE IN PRODUCTION!
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    print(f"\n[DEBUG] Executing query: {query}")
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"[ERROR] SQL Error: {e}")
        user = None
    finally:
        conn.close()
    
    return user


# ============================================================================
# SECURE FUNCTIONS - PROPER IMPLEMENTATION
# ============================================================================

def check_credentials_secure(username, password):
    """
    SECURE: This function uses parameterized queries (prepared statements).
    SQL Injection is not possible because user input is properly escaped.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # SECURE: Parameterized query - user input is treated as data, not code
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    
    print(f"\n[DEBUG] Executing parameterized query with username={username}")
    
    try:
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"[ERROR] SQL Error: {e}")
        user = None
    finally:
        conn.close()
    
    return user


def get_all_users():
    """Get all users from database (for demonstration)."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, full_name, balance FROM users")
    users = cursor.fetchall()
    conn.close()
    return users


if __name__ == '__main__':
    # Initialize database when run directly
    init_database()
    print("\n[+] Database ready!")
