
from fastapi import FastAPI

from app.database import engine, Base
from app.models.student import Student
from app.routers import student as student_router

# Create FastAPI application
app = FastAPI(
    title="Student Admission Management API",
    description="REST API for managing student admissions",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register student router
app.include_router(student_router.router)


# Home endpoint
@app.get("/")
def root():
    return "Root Module at base Address"