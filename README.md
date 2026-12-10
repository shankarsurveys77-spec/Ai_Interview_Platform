🎯 AI Interview Platform

A web-based interview preparation platform developed using Python and FastAPI. It helps students and job seekers prepare for technical interviews by practicing questions, submitting answers, evaluating performance, and tracking interview history.

🚀 Project Overview

AI Interview Platform provides an interactive environment for candidates to improve their technical interview skills.

Users can register, log in, select interview categories, practice questions, submit answers, view results, and track previous interview attempts.

✨ Features

- User Registration and Login
- Secure Password Hashing
- Interactive Dashboard
- Multiple Interview Categories
- Random Interview Questions
- Answer Submission
- Answer Evaluation
- Interview Results
- Interview History
- Edit Interview Records
- Responsive User Interface
- Database Management

🛠️ Technologies Used

Backend

- Python
- FastAPI
- SQLAlchemy
- MySQL

Frontend

- HTML5
- CSS3
- JavaScript
- Jinja2 Templates

Tools

- Visual Studio Code
- Git
- GitHub
- Uvicorn

📂 Project Structure

ai_interview_platform/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── edit_interview.html
│   ├── history.html
│   ├── index.html
│   ├── interview.html
│   ├── login.html
│   ├── register.html
│   └── result.html
│
├── auth.py
├── create_db.py
├── create_tables.py
├── database.py
├── evaluator.py
├── main.py
├── models.py
├── questions.py
│
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to Project Directory

cd ai_interview_platform

3. Create Virtual Environment

python -m venv venv

4. Activate Virtual Environment

venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Configure MySQL Database

Create the database:

CREATE DATABASE ai_interview_db;

Configure your MySQL connection details in "database.py".

7. Create Database Tables

python create_db.py
python create_tables.py

8. Run the Application

uvicorn main:app --reload

Open your browser:

http://127.0.0.1:8000

🎯 Project Objective

The main objective of AI Interview Platform is to help students and job seekers improve their technical interview preparation through an interactive web application.

It helps candidates practice interview questions, evaluate answers, review performance, and build confidence before attending real-world interviews.

🔮 Future Enhancements

- Advanced Answer Evaluation
- More Technical Interview Categories
- Performance Analytics
- AI-Based Feedback
- Mock Interview Sessions

👨‍💻 Technologies

Python | FastAPI | MySQL | SQLAlchemy | HTML | CSS | JavaScript

---

AI Interview Platform – Practice Today, Perform Better Tomorrow!