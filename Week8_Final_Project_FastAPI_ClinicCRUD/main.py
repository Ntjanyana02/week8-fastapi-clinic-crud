
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import Base, engine, get_db
import schemas, crud
from models import Patient, Appointment

app = FastAPI(title="Clinic Booking API", version="1.0.0")

# Create tables (only for demo/SQLite). In production use migrations.
Base.metadata.create_all(bind=engine)

# Patients
@app.post("/patients/", response_model=schemas.PatientOut, status_code=201)
def create_patient(payload: schemas.PatientCreate, db: Session = Depends(get_db)):
    # Unique checks (email/phone) are enforced by DB; catch clean error
    return crud.create_patient(db, payload)

@app.get("/patients/", response_model=List[schemas.PatientOut])
def list_patients(db: Session = Depends(get_db)):
    return crud.get_patients(db)

@app.get("/patients/{patient_id}", response_model=schemas.PatientOut)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = crud.get_patient(db, patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    return patient

@app.put("/patients/{patient_id}", response_model=schemas.PatientOut)
def update_patient(patient_id: int, payload: schemas.PatientUpdate, db: Session = Depends(get_db)):
    patient = crud.get_patient(db, patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    return crud.update_patient(db, patient, payload)

@app.delete("/patients/{patient_id}", status_code=204)
def delete_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = crud.get_patient(db, patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    crud.delete_patient(db, patient)
    return

# Appointments
@app.post("/appointments/", response_model=schemas.AppointmentOut, status_code=201)
def create_appointment(payload: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    # ensure patient exists
    if not crud.get_patient(db, payload.patient_id):
        raise HTTPException(400, "Invalid patient_id")
    return crud.create_appointment(db, payload)

@app.get("/appointments/", response_model=List[schemas.AppointmentOut])
def list_appointments(patient_id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    return crud.get_appointments(db, patient_id=patient_id)

@app.get("/appointments/{appointment_id}", response_model=schemas.AppointmentOut)
def get_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appt = crud.get_appointment(db, appointment_id)
    if not appt:
        raise HTTPException(404, "Appointment not found")
    return appt

@app.put("/appointments/{appointment_id}", response_model=schemas.AppointmentOut)
def update_appointment(appointment_id: int, payload: schemas.AppointmentUpdate, db: Session = Depends(get_db)):
    appt = crud.get_appointment(db, appointment_id)
    if not appt:
        raise HTTPException(404, "Appointment not found")
    return crud.update_appointment(db, appt, payload)

@app.delete("/appointments/{appointment_id}", status_code=204)
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appt = crud.get_appointment(db, appointment_id)
    if not appt:
        raise HTTPException(404, "Appointment not found")
    crud.delete_appointment(db, appt)
    return
