# AI Resume Analyzer (Django)

Django web app that analyzes a resume file against a job description and stores results (score, meets_requirements, matched/missing skills) in the database

## Tech Stack
- Python
- Django
- Database: SQLite (default) or PostgreSQL
- Stores analyses in `ResumeAnalysis` model

## Features
- Upload resume file (`resumes/` media storage)
- Paste job description text
- Generates:
  - `score` (percentage)
  - `meets_requirements` (bool)
  - `matched_skills`, `missing_skills`, `jd_skills` 

## Project Setup

## Create & activate venv
**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate

## Install dependencies
-  pip install -r requirements.txt
-  pip install psycopg2-binary (PostgreSQL)

## Migration 
- python manage.py makemigrations
- python manage.py migrate

## Run Command
-  python manage.py runserver
