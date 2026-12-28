# Flask Login & Registration System

A beginner-friendly authentication web application built using Python Flask. This project allows users to register, log in securely, view their profile dashboard, and log out.

## Features

- **User Registration:** Register with first name, last name, mobile number, email, and password.
- **User Login:** Authenticate users using email and password.
- **Password Hashing:** Securely store passwords using Werkzeug password hashing.
- **Form Validation:** Validate user input using Flask-WTF and WTForms.
- **User Dashboard:** Display logged-in user's profile information.
- **Session Management:** Manage user authentication using Flask-Login.
- **Flash Messages:** Display success and error notifications.
- **Logout:** Securely log out authenticated users.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-WTF
- WTForms
- Flask-Login
- Werkzeug
- HTML
- Bootstrap 4

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Patel-Het06/Flask-login-form-exercise-.git
```

### 2. Navigate to the project directory

```bash
cd Flask-login-form-exercise-
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```bash
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install Flask Flask-SQLAlchemy Flask-WTF WTForms Flask-Login email-validator
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000/
```

## Application Workflow

1. New users can register by providing their details.
2. Registered users can log in using their email and password.
3. After successful authentication, users are redirected to their dashboard.
4. The dashboard displays the logged-in user's profile information.
5. Users can log out and return to the registration page.

## Learning Outcomes

Through this project, I practiced:

- Building web applications using Flask.
- Creating and validating forms using Flask-WTF.
- Performing database operations using Flask-SQLAlchemy.
- Implementing user authentication with Flask-Login.
- Hashing and verifying passwords.
- Managing user sessions and protected routes.
- Using Jinja2 template inheritance.

## Author

**Het Patel**

GitHub: [Patel-Het06](https://github.com/Patel-Het06)

---

*This project was developed as part of my Python Flask learning and practice journey.*
