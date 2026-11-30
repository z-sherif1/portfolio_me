# Portfolio

A personal portfolio website built with Django. Content (profile, skills, projects, education) is managed in the Django admin and stored in the database, so there is nothing to edit in the code to add a project.

## Features
- Home page with profile and featured projects
- Projects list and a detail page per project (slug URL) with extra images
- Contact form that saves messages
- Skills grouped by category, education, profile image and resume upload
- Django admin for all content

## Tech stack
Python, Django, SQLite, Pillow, HTML/CSS/JavaScript

## Project structure
- `portfolio/` models, views, forms, URLs
- `config/` project settings
- `templates/portfolio/`, `static/`

## Run locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/admin/, add your Profile and Projects, then visit http://127.0.0.1:8000/.
Uploaded images go to `media/`, which is git-ignored.
