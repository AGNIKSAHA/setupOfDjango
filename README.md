# Django Project Setup

This repository contains a basic Django project setup following best practices for local development and scalability.

## Prerequisites
- Python 3.10+
- pip
- virtualenv
- Git

## Setup

### Clone Repository
```bash
git clone <repository-url>
cd <project-directory>
```

### Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
```

### Install Dependencies
```bash
pip install django
pip freeze > requirements.txt
```

### Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Superuser
```bash
python manage.py createsuperuser
```

### Run Server
```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000/
