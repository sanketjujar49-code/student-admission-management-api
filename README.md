<<<<<<< HEAD
# Student Admission Management API

A REST API built using Python and FastAPI to manage student admission records.

## Technologies Used
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Uvicorn

## Features
- Create a student
- Retrieve all students
- Retrieve a student by ID
- Update student details
- Delete a student
- View student statistics

## Project Structure
```text
student-admission-api/
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
├── requirements.txt
├── .gitignore
└── Student_Admission_API.postman_collection.json
```

## Installation and Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the API:

```bash
python -m uvicorn app.main:app --reload
```

## API Documentation

After starting the server, open:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Create student |
| GET | `/students/` | Get all students |
| GET | `/students/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |
| GET | `/students/statistics` | Get student statistics |

## API Testing

Postman collection: `Student_Admission_API.postman_collection.json`
=======
# student-admission-management-api
REST API for managing student admissions using Python, FastAPI, SQLAlchemy and SQLite.
>>>>>>> 8cb0c95dce8c2171ba23f4b03cebf4317599f25d
