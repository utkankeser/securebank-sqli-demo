# SecureBank - SQL Injection Vulnerability Demo

A mini web application designed to demonstrate SQL Injection vulnerability exploitation and remediation for educational purposes.

## 🎯 Project Purpose

This project simulates a real-world security assessment by:
1. Developing a small web application with an **intentional vulnerability**
2. Demonstrating how to **exploit** the vulnerability
3. Implementing a **fix** and verifying it works

## ⚠️ Disclaimer

**FOR EDUCATIONAL USE ONLY** - This application contains intentional security vulnerabilities. Never deploy to production or target real systems.

## 🚀 Quick Start

### Requirements
- Python 3.x
- pip

### Installation

```bash
pip install -r requirements.txt
```

### Run Vulnerable Version
```bash
python app.py
```

### Run Secure Version
```bash
python app.py --secure
```

Then open: **http://localhost:5000**

## 🔐 Demo Credentials

| Username | Password |
|----------|----------|
| admin | admin123 |
| john_doe | password123 |
| jane_smith | securepass |

## 🎯 SQL Injection Attack

In vulnerable mode, try:
- **Username:** `admin' --`
- **Password:** `anything`

This bypasses authentication!

## 📁 Project Structure

```
vuln_sec/
├── app.py              # Flask application
├── database.py         # Vulnerable & secure DB functions
├── requirements.txt    # Dependencies
├── templates/          # HTML templates
├── static/            # CSS styling
└── docs/
    ├── walkthrough.md      # Step-by-step guide
    └── security_report.md  # Technical report
```

## 📚 Documentation

- [Walkthrough](docs/walkthrough.md) - How to run and test
- [Security Report](docs/security_report.md) - Technical vulnerability analysis

## 🛡️ Vulnerability Details

| Field | Value |
|-------|-------|
| Type | SQL Injection (CWE-89) |
| OWASP | A03:2021 – Injection |
| Severity | Critical (CVSS 9.8) |
| Fix | Parameterized Queries |

---

*Created for Security Course - January 2026*
