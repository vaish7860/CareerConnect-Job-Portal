# CareerConnect – Job Portal

CareerConnect is a web-based job portal developed using Python and Django. It provides a platform where job seekers can find job opportunities and employers can post vacancies and manage applications.

## Project Overview

The application has two types of users:

- **Job Seekers:** Can browse jobs, view job details, apply for jobs and track their applications.
- **Employers:** Can post job openings, manage their job listings and review applications received.

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite
- Visual Studio Code

## Features

### Job Seeker
- User registration and login
- Job seeker dashboard
- Browse available jobs
- View job details
- Apply for jobs
- View submitted applications
- Manage profile information

### Employer
- Employer registration and login
- Employer dashboard
- Post new job openings
- Edit and delete job postings
- View received applications
- Accept or reject applications

## Project Structure

```text
CareerConnect/
│
├── careerconnect/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── jobs/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
└── .gitignore
```

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/vaish7860/CareerConnect-Job-Portal.git
```

2. Open the project folder:

```bash
cd CareerConnect-Job-Portal
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

5. Install Django:

```bash
pip install django
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Database

The project uses Django models and SQLite for database management.

The main application models include:

- UserProfile
- Job
- Application

Database migrations are included in the repository to create the required tables.

## Project Purpose

This project was developed as part of an internship to gain practical experience in Python, Django, database management and web application development.

## Author

Vaishnavi Patil

Computer Science and Engineering
