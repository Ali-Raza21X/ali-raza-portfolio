# 📚 Flask Library Management System

A modern full-stack Library Management System built using Flask, SQLite, SQLAlchemy, and responsive frontend design.

This project includes authentication, role-based dashboards, book borrowing/return functionality, admin management system, and responsive UI.

---

# 🚀 Features

## 👤 Authentication System
- User Registration
- User Login
- Secure Password Hashing
- Logout System

---

## 🛡️ Role-Based Access

### Admin Features
- Admin Dashboard
- Add Books
- Delete Books
- View All Borrowers
- View Borrow History
- Manage Library Books
- View Total Statistics

### User Features
- User Dashboard
- View Books
- Search Books
- Borrow Books
- Return Books
- My Borrowed Books Page
- Borrow History Tracking

---

# 📖 Book Management System

- Add New Books
- View All Books
- Search Books
- Borrow Available Books
- Return Borrowed Books
- Availability Status System

---

# 📊 Dashboard System

## Admin Dashboard
- Total Books
- Total Users
- Active Borrowers
- Available Books

## User Dashboard
- Total Books
- My Borrowed Books

---

#  Frontend Features

- Responsive Design
- Sidebar Navigation
- Mobile Friendly Layout
- Flash Messages
- Loading States
- Modern Cards & Tables
- Animations
- Professional Dashboard UI

---

# 🛠️ Tech Stack

## Backend
- Python
- Flask
- Flask-Login
- Flask-WTF
- SQLAlchemy

## Database
- SQLite

## Frontend
- HTML5
- CSS3
- Boxicons
- Responsive Design

---

# 📂 Project Structure

```bash
library-system/
│
├── app/
│   ├── routes/
│   │   ├── admin_routes.py
│   │   └── user_routes.py
│   │
│   ├── forms.py
│   ├── models.py
│   ├── extensions.py
│   └── __init__.py
│
├── static/
├── templates/
├── instance/
├── app.py
├── config.py
├── requirements.txt
├── run.py
└── README.md
```

---


## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
python run.py
```

---

# 🔐 Default Roles

- Admin
- User

Role-based access is implemented for secure management.

---

# 📌 Future Improvements

- Book Cover Upload
- Email Notifications
- Pagination
- Dark Mode
- REST API
- Advanced Search Filters

---

# 👨‍💻 Developed By

Ali Raza

Built for learning, portfolio, internships, and backend development practice.