Visa Application Submission Platform

A single-product, automation-first web platform to prepare and submit electronic travel authorization applications.

This project includes:

Frontend: Next.js multi-step form, user dashboard, admin dashboard

Backend: FastAPI, SQLite (or PostgreSQL), JWT authentication

Automation: Playwright for controlled submission

Human-in-the-loop: Admin can review flagged applications

OCR & File Processing: Passport and photo uploads

Project Structure
visa-platform/
│
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── database.py
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── applications.py
│   │   │   └── admin.py
│   │   └── workers.py
│   ├── requirements.txt
│   └── celeryconfig.py
│
├── frontend/         # Next.js frontend
│   ├── pages/
│   ├── components/
│   ├── package.json
│   └── styles/
│
├── automation/       # Playwright automation scripts
│   └── submit_visa.py
├── .env
└── README.md

Features

Multi-step application form

Passport and photo upload with validation

User dashboard to track application status

Admin dashboard for reviewing and approving/rejecting applications

Automation using Playwright to submit applications

Optional OCR integration (Google Vision or AWS Textract)

Installation
Backend

Create virtual environment and activate it:

cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Create .env file:

DATABASE_URL=sqlite:///./visa.db
SECRET_KEY=your_secret_key_here


Run backend:

uvicorn app.main:app --reload

Frontend

Install dependencies:

cd frontend
npm install


Run frontend:

npm run dev


Open your browser at http://localhost:3000.

Celery Worker (Automation)

Start Redis server (required by Celery):

redis-server


Run worker:

cd backend
celery -A app.workers worker --loglevel=info

Usage

Visit frontend at http://localhost:3000

Register a new user or login

Fill the multi-step visa application form

Upload passport and photo files

Submit the application

Admin can log in to review and approve/reject applications

Notes

For production, replace SQLite with PostgreSQL

Make sure .env secrets are never pushed to GitHub

uploads/ folder stores temporary passport/photo files

Playwright automation simulates submitting the application

License

This project is for educational/demo purposes.