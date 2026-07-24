# Student Hub

Simple web-based student management app using Flask and CSV storage.

## Features
- Add, edit, delete student records
- Search students by name or roll number
- Roll Number used as primary (unique) identifier
- Shows total students, average marks, and top marks

## Requirements
- Python 3.8+ (venv recommended)
- Flask

## Install
```powershell
# create and activate venv (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install Flask
pip install Flask
```

If you already have the included venv, run with:
```powershell
d:/projects/.venv/Scripts/python.exe python.py
```

## Run
```powershell
python python.py
# or using venv path above
```

The app will start on `http://127.0.0.1:5000`.

## Routes
- `/` — Add Student (default landing page)
- `/students` — All Student Information (list + stats)
- `/add` — Add Student (form)
- `/edit/<roll_no>` — Edit student with Roll No
- `/delete/<roll_no>` — Delete student (POST)

## Data
Student records are stored in `students.csv` in the project folder.

## Notes
- `Roll No` is treated as the primary key and cannot be duplicated.
- The app runs in Flask debug mode by default (development only).

If you'd like, I can also create a `requirements.txt` or add a simple Dockerfile.