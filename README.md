
# Pelocal To-Do (Django — No ORM)

A simple To-Do list application built with **Django** that demonstrates RESTful APIs, HTML templates, and raw SQL database access (no ORM / no generic ViewSets).  
This project is intended for a technical assignment and includes CRUD operations, templates, tests, and proper documentation.

---

## Features
- CRUD REST APIs for tasks (JSON)
- Responsive UI using Django templates + simple CSS
- JavaScript fetch-based client to integrate templates with API
- Raw SQL database operations (no Django ORM)
- SQLite storage (`todo.db`)
- Test suite using `pytest` & `pytest-django`
- Clean project structure and detailed documentation

---

## Tech Stack
- Python 3.12+
- Django 5.x
- SQLite
- pytest & pytest-django
- No ORM used

---

## Setup Instructions

### 1. Clone or extract the project
```
git clone <repo-url>
cd pelocalTodo
```

### 2. Create virtual environment
Windows:
```
python -m venv env
env\Scripts\activate
```

Mac/Linux:
```
python3 -m venv env
source env/bin/activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Apply Django’s built-in migrations
```
python manage.py migrate
```

### 5. Initialize raw SQL database (creates tasks table)
```
python - <<'PY'
from todo import db
db.init_db()
print("Initialized tasks DB")
PY
```

### 6. Run the development server
```
python manage.py runserver
```

Open:
- UI → http://127.0.0.1:8000/
- Add Task → http://127.0.0.1:8000/add/

---

## Database Details

### Django DB (db.sqlite3)
Used only by Django’s built-in apps (admin, auth, sessions).

### Todo DB (todo.db)
Used for tasks table (raw SQL).

### Tasks schema
```
id INTEGER PRIMARY KEY AUTOINCREMENT
title TEXT NOT NULL
description TEXT
due_date TEXT
status TEXT
created_at TEXT
updated_at TEXT
```

---

## API Documentation

### Base URL
```
/api/tasks/
```

---

### 📌 1. List tasks  
**GET** `/api/tasks/`

**Response 200**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk and Bread",
      "due_date": "2025-11-20",
      "status": "pending"
    }
  ]
}
```

---

### 📌 2. Create task  
**POST** `/api/tasks/`  
Headers:  
`Content-Type: application/json`

**Body**
```json
{
  "title": "Example Task",
  "description": "Description",
  "due_date": "2025-11-21",
  "status": "pending"
}
```

**Response 201**
```json
{
  "id": 1,
  "title": "Example Task",
  "description": "Description",
  "due_date": "2025-11-21",
  "status": "pending"
}
```

---

### 📌 3. Get single task  
**GET** `/api/tasks/<id>/`

**Responses**
- `200 OK`
- `404 Not Found`

---

### 📌 4. Update task  
**PUT** `/api/tasks/<id>/`

**Body**
```json
{
  "status": "done"
}
```

---

### 📌 5. Delete task  
**DELETE** `/api/tasks/<id>/`

**Response**
```json
{"deleted": true}
```

---

## Templates

### `/templates/todo/index.html`
- Displays task list
- Uses JavaScript fetch for actions

### `/templates/todo/add_task.html`
- Form to create new task

### `/static/todo/styles.css`
- Clean responsive UI

---

## Running Tests

### 1. Run pytest
```
pytest -v
```

### 2. Coverage
```
coverage run -m pytest
coverage report -m
```

Expected:
```
2 tests + edge case tests = 90%+ coverage
```

---

## Project Structure
```
pelocalTodo/
│ manage.py
│ requirements.txt
│ README.md
│ pytest.ini
├── pelocalTodo/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── todo/
    ├── views.py
    ├── db.py
    ├── urls.py
    ├── static/todo/
    ├── templates/todo/
    └── tests/
```

---

## Submission Checklist
- [x] APIs working
- [x] Templates integrated with APIs
- [x] Raw SQL (no ORM) usage
- [x] Tests written and passing
- [x] Coverage above 80%
- [x] README with documentation
- [x] requirements.txt included
- [x] Code clean & logged

---

## Author
Divyanshi Agrawal
Assignment Project – Pelocal Fintech Pvt. Ltd.  
Built for evaluation purpose.
