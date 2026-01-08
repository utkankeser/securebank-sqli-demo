# SecureBank Vulnerability Project - Walkthrough

## Project Summary

This project demonstrates a **SQL Injection vulnerability** in a web application, shows how to exploit it, and provides a secure fix. This is for educational purposes only.

---

## Quick Start Guide

### Prerequisites
- Python 3.x installed
- pip package manager

### Installation

```bash
cd c:\Users\acer\Desktop\vuln_sec
pip install -r requirements.txt
```

### Running the Application

**Vulnerable Mode** (SQL injection works):
```bash
python app.py
```

**Secure Mode** (SQL injection blocked):
```bash
python app.py --secure
```

Then open your browser to: **http://localhost:5000**

---

## Demo Credentials

| Username | Password | Full Name | Balance |
|----------|----------|-----------|---------|
| admin | admin123 | System Administrator | $50,000.00 |
| john_doe | password123 | John Doe | $15,750.50 |
| jane_smith | securepass | Jane Smith | $32,400.75 |
| bob_wilson | bob2024 | Bob Wilson | $8,900.25 |

---

## Testing the Vulnerability

### Step 1: Run in Vulnerable Mode

```bash
python app.py
```

You should see:
```
[!] WARNING: Running in VULNERABLE mode!
[!] SQL Injection attacks are possible!
```

### Step 2: Test Normal Login

1. Go to http://localhost:5000
2. Enter: `admin` / `admin123`
3. Click "Sign In"
4. ✅ You should see the dashboard with $50,000.00 balance

### Step 3: Test SQL Injection Attack

1. Click "Logout" to return to login page
2. Enter:
   - **Username:** `admin' --`
   - **Password:** `wrongpassword` (or anything)
3. Click "Sign In"
4. ⚠️ **You should be logged in WITHOUT the correct password!**

This works because the `' --` in SQL is:
- `'` closes the username string
- `--` comments out the rest of the query (including password check)

---

## Testing the Fix

### Step 1: Stop the Server
Press `Ctrl+C` in the terminal

### Step 2: Run in Secure Mode

```bash
python app.py --secure
```

You should see:
```
[*] Running in SECURE mode (SQL Injection protected)
[*] Parameterized queries are enabled
```

### Step 3: Retry the Attack

1. Go to http://localhost:5000
2. Enter:
   - **Username:** `admin' --`
   - **Password:** `wrongpassword`
3. Click "Sign In"
4. ❌ **Login fails with "Invalid username or password"**

### Step 4: Verify Normal Login Still Works

1. Enter: `admin` / `admin123`
2. ✅ Login succeeds

---

## The Vulnerability Explained

### Vulnerable Code (database.py)

```python
def check_credentials_vulnerable(username, password):
    # DANGEROUS: User input directly in query string
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()
```

### Attack Vector

When user enters `admin' --` as username:

```sql
-- Intended query:
SELECT * FROM users WHERE username = 'admin' AND password = 'admin123'

-- Actual query executed:
SELECT * FROM users WHERE username = 'admin' --' AND password = 'wrongpassword'
                                             ↑
                                    Comment starts here - password ignored!
```

---

## The Fix Explained

### Secure Code (database.py)

```python
def check_credentials_secure(username, password):
    # SAFE: Parameterized query - input treated as data, not code
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone()
```

### Why It Works

- The `?` placeholders tell the database: "user input goes here"
- The database treats input as **data**, not **SQL code**
- Special characters like `'` and `--` are automatically escaped

---

## Project Structure

```
vuln_sec/
├── app.py                    # Main Flask application
├── database.py               # Database queries (vulnerable & secure)
├── requirements.txt          # Python dependencies
├── securebank.db            # SQLite database (auto-created)
├── templates/
│   ├── login.html           # Login page
│   └── dashboard.html       # User dashboard
├── static/
│   └── style.css            # Styling
└── docs/
    ├── security_report.md   # Detailed vulnerability report
    └── walkthrough.md       # This file
```

---

## Key Files to Review

### 1. database.py - The Core Vulnerability

Look at lines with:
- `check_credentials_vulnerable()` - The vulnerable function
- `check_credentials_secure()` - The fixed function

### 2. app.py - Mode Switching

The `SECURE_MODE` variable determines which function is used:
```python
if SECURE_MODE:
    user = check_credentials_secure(username, password)
else:
    user = check_credentials_vulnerable(username, password)
```

---

## Summary

| Aspect | Vulnerable Mode | Secure Mode |
|--------|-----------------|-------------|
| Query Type | String concatenation | Parameterized query |
| SQL Injection | ⚠️ Works | ✅ Blocked |
| Normal Login | ✅ Works | ✅ Works |
| Command | `python app.py` | `python app.py --secure` |

---

## References

- [OWASP SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
- [CWE-89: SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
- [OWASP Top 10 2021](https://owasp.org/Top10/)

---

*Project completed: January 2026*
