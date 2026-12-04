# CarePoint Clinic Appointment System

A learning-project starter built with Flask, SQLAlchemy, Flask-Login, Flask-WTF and SQLite.

## Features included
- Patient registration and login
- Password hashing
- Patient and administrator roles
- Appointment booking and cancellation
- Doctor management for administrators
- Appointment status management
- CSRF protection on forms
- ORM-based database access
- Jinja autoescaping
- Security information page
- Responsive layout

## Setup on Windows (VS Code)

1. Install Python 3.12 or newer.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:

   ```powershell
   py -3.12 -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   Then activate again.

6. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Copy `.env.example` to `.env` and replace `SECRET_KEY` with a long random value.
8. Start the application:

   ```powershell
   python run.py
   ```

9. Open http://127.0.0.1:5000 in your browser.

## Starter administrator
- Email: `admin@clinic.local`
- Password: `ChangeMe123!`

Change this password and remove/replace the development bootstrap account before any public deployment. This starter is for demonstration only; do not enter real patient medical information.

## Important next steps
- Add database migrations.
- Add doctor availability and appointment-duration rules.
- Add tests for authentication, authorization, booking conflicts and validation.
- Add production PostgreSQL configuration, secure cookie settings, HTTPS and logging before deployment.
# clinic-management-system
