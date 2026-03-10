# Gym Management System
A full-stack web application built with Python, Django, and MySQL.

## Features
- Member management (add, edit, delete, search, filter)
- Trainer management
- Equipment tracking
- Membership plans
- Payment recording & tracking
- Enquiry management
- Admin dashboard with stats & alerts

## Setup Instructions

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create MySQL database
```sql
CREATE DATABASE gym_db;
```

### 3. Update database credentials
Edit `gym_management/settings.py`:
```python
DATABASES = {
    'default': {
        'NAME': 'gym_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py createsuperuser
```

### 6. Run server
```bash
python manage.py runserver
```

### 7. Open in browser
Visit: http://127.0.0.1:8000

## Tech Stack
- Backend: Python, Django (MVT Architecture)
- Frontend: HTML5, CSS3, Bootstrap 5, JavaScript
- Database: MySQL
- Auth: Django built-in authentication
