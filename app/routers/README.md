# Student Admission Management API

## Project Overview

The Student Admission Management API is a RESTful backend application developed using Python and FastAPI. It allows users to manage student admission records, retrieve student information, update records, delete records, and view admission statistics.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Swagger UI

## Features

- Create new student records.
- Retrieve all student records.
- Retrieve individual student details by ID.
- Update existing student information.
- Delete student records.
- View student admission statistics.
- Validate email addresses.
- Ensure phone numbers contain exactly 10 digits.
- Validate academic year between 1 and 4.
- Prevent duplicate email addresses.

## Project Structure

```text
student-admission-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   │   └── student.py
│   ├── schemas/
│   │   └── student.py
│   └── routers/
│       └── student.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── student_admission.db
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd student-admission-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /students/ | Create a student |
| GET | /students/ | Retrieve all students |
| GET | /students/{student_id} | Retrieve student by ID |
| PUT | /students/{student_id} | Update student |
| DELETE | /students/{student_id} | Delete student |
| GET | /students/statistics | Retrieve admission statistics |

## Student Fields

| Field | Description |
|---|---|
| id | Automatically generated student ID |
| name | Student name |
| email | Unique student email |
| phone | 10-digit phone number |
| course | Student course |
| year | Academic year (1–4) |

## Database

SQLite is used to store student admission records. SQLAlchemy is used for database operations and ORM mapping.

## Developer

Developed as a Python Backend Development assessment project.