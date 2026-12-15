# EduFlow

EduFlow is a Django-based learning platform under development. The project is designed to manage users, courses, lessons, and course enrollments in one application.

## Current Features

- Custom user model based on Django's `AbstractUser`
- Teacher and student role flags
- Optional phone number for users
- Course management with titles, descriptions, teachers, and creation dates
- Lesson management with ordered course content
- Course enrollment records with duplicate-enrollment protection
- Django admin registration for the custom user model
- SQLite database for local development

## Technology Stack

- Python
- Django 6.1.4
- SQLite
- Django Admin

## Project Structure

```text
EduFlow/
├── eduflow/
│   ├── academy/          # Courses, lessons, and enrollments
│   ├── users/            # Custom user model and user administration
│   ├── eduflow/          # Project settings, URLs, ASGI, and WSGI configuration
│   ├── db.sqlite3        # Local development database
│   └── manage.py         # Django management utility
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd EduFlow
```

### 2. Create and activate a virtual environment

#### Windows

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

#### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Django

```bash
pip install django
```

### 4. Apply migrations

Run the following commands from the `eduflow` directory:

```bash
cd eduflow
python manage.py makemigrations
python manage.py migrate
```

### 5. Create an admin user

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Then open:

- Application: <http://127.0.0.1:8000/>
- Admin panel: <http://127.0.0.1:8000/admin/>

## Data Models

### User

The custom user model extends Django's `AbstractUser` and adds:

- `is_teacher`
- `is_student`
- `phone_number`

### Course

A course has a title, description, creation timestamp, and teacher.

### Lesson

A lesson belongs to a course and includes a title, content, and display order.

### Enrollment

An enrollment connects a student to a course and records the enrollment date. A student cannot be enrolled in the same course more than once.

## Development Status

EduFlow is currently in the early development stage. The core data models and admin setup are available, while application views, public URLs, authentication flows, and user-facing pages are still being expanded.

## License

No license has been specified yet.
