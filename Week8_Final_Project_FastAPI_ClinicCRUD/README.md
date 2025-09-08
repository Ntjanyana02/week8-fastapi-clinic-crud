
# Week 8 Final Project — FastAPI CRUD (Clinic Booking System)

This repository is my solution for **Question 2: CRUD Application with FastAPI**.

## ✅ Overview
A simple Clinic Booking API with two main entities:
- **Patients** (id, full_name, email, phone)
- **Appointments** (id, patient_id, appointment_time, reason, status)

Relationships:
- One **Patient** → Many **Appointments**

Built with:
- **FastAPI**
- **SQLAlchemy**
- **MySQL** (recommended) or **SQLite** (fallback for quick local run)
- **Pydantic** for request/response models

## 📁 Project Structure
```
.
├── main.py               # FastAPI app & routes
├── database.py           # DB engine & session
├── models.py             # SQLAlchemy ORM models
├── schemas.py            # Pydantic models
├── crud.py               # CRUD helpers
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment variables
├── sql/clinic_schema.sql # MySQL schema (DDL)
└── README.md
```

## 🚀 Getting Started

### 1) Clone & install deps
```bash
git clone <your-repo-url>.git
cd Week8_Final_Project_FastAPI_ClinicCRUD
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Configure database
Copy `.env.example` → `.env` and set a **MySQL** URL:
```
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/clinic_db
```

> Quick local option: leave it blank or set to SQLite for instant run:
```
DATABASE_URL=sqlite:///./clinic.db
```

### 3) Create database & tables (MySQL)
- Create the database first (or run the provided SQL):
```bash
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS clinic_db;"
mysql -u root -p clinic_db < sql/clinic_schema.sql
```
> If using SQLite, tables will be created automatically on first run.

### 4) Run the server
```bash
uvicorn main:app --reload
```
Open interactive docs: **http://127.0.0.1:8000/docs**

## 🧪 Example API Usage

### Create a Patient
```bash
curl -X POST http://127.0.0.1:8000/patients/ -H "Content-Type: application/json" -d '{
  "full_name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "+266-555-1234"
}'
```

### List Patients
```bash
curl http://127.0.0.1:8000/patients/
```

### Create an Appointment
```bash
curl -X POST http://127.0.0.1:8000/appointments/ -H "Content-Type: application/json" -d '{
  "patient_id": 1,
  "appointment_time": "2025-09-25T10:30:00",
  "reason": "Routine check-up"
}'
```

### List Appointments
```bash
curl http://127.0.0.1:8000/appointments/
```

## 📚 API Endpoints

### Patients
- `POST /patients/` — create
- `GET /patients/` — list
- `GET /patients/{patient_id}` — retrieve
- `PUT /patients/{patient_id}` — update
- `DELETE /patients/{patient_id}` — delete

### Appointments
- `POST /appointments/` — create
- `GET /appointments/` — list (filter by `patient_id` optional)
- `GET /appointments/{appointment_id}` — retrieve
- `PUT /appointments/{appointment_id}` — update
- `DELETE /appointments/{appointment_id}` — delete

## 🧰 Notes
- This project **fulfills Question 2** requirements (CRUD for two entities with a database).
- A MySQL **DDL** is included in `sql/clinic_schema.sql`.
- For Question 1 instead, you can submit only the `sql/clinic_schema.sql`.

## 📝 License
MIT
