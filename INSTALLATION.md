i should look like human typed
I understand. You want it to look like a student or fresher personally wrote the installation guide—not overly polished, robotic, or AI-generated.

Use this simpler version:

Installation Guide
This guide explains how to set up and run the Student Admission Management API on your system.

Step 1: Download the project
First, open the terminal and download the project from GitHub.

git clone https://github.com/sanketjujar49-code/student-admission-management-api.git

Go inside the project folder:

cd student-admission-management-api

Step 2: Create virtual environment
Create a virtual environment for the project.

python -m venv .venv

Activate it using:

.\.venv\Scripts\Activate.ps1

Step 3: Install packages
Install all the required Python packages using the requirements file.

pip install -r requirements.txt

Step 4: Run the project
Now start the FastAPI application.

python -m uvicorn app.main:app --reload

Once the server starts, the API will run locally on your system.

Step 5: Test the API
Open this URL in your browser:

http://127.0.0.1:8000/docs

You can check all the API endpoints and test operations like adding, viewing, updating and deleting student records.

Step 6: Stop the server
After testing, press Ctrl + C in the terminal to stop the server.

Database
The project uses SQLite for storing student details. The database and tables are created automatically when you run the application.

GitHub Repository
https://github.com/sanketjujar49-code/student-admission-management-api

This version uses simpler wording and a more natural writing style while keeping all the necessary installation steps.