
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import Patient, Appointment
import schemas

# Patients
def create_patient(db: Session, payload: schemas.PatientCreate) -> Patient:
    patient = Patient(**payload.model_dump())
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

def get_patients(db: Session):
    return db.execute(select(Patient)).scalars().all()

def get_patient(db: Session, patient_id: int):
    return db.get(Patient, patient_id)

def update_patient(db: Session, patient: Patient, payload: schemas.PatientUpdate):
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(patient, k, v)
    db.commit()
    db.refresh(patient)
    return patient

def delete_patient(db: Session, patient: Patient):
    db.delete(patient)
    db.commit()

# Appointments
def create_appointment(db: Session, payload: schemas.AppointmentCreate) -> Appointment:
    appt = Appointment(**payload.model_dump())
    db.add(appt)
    db.commit()
    db.refresh(appt)
    return appt

def get_appointments(db: Session, patient_id: int | None = None):
    stmt = select(Appointment)
    if patient_id is not None:
        stmt = stmt.where(Appointment.patient_id == patient_id)
    return db.execute(stmt).scalars().all()

def get_appointment(db: Session, appointment_id: int):
    return db.get(Appointment, appointment_id)

def update_appointment(db: Session, appt: Appointment, payload: schemas.AppointmentUpdate):
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(appt, k, v)
    db.commit()
    db.refresh(appt)
    return appt

def delete_appointment(db: Session, appt: Appointment):
    db.delete(appt)
    db.commit()
