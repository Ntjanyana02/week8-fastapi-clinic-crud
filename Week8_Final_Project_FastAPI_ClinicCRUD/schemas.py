
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from models import AppointmentStatus

# Patients
class PatientBase(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    phone: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=120)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class AppointmentBase(BaseModel):
    patient_id: int
    appointment_time: datetime
    reason: Optional[str] = Field(None, max_length=255)
    status: Optional[AppointmentStatus] = AppointmentStatus.scheduled

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    appointment_time: Optional[datetime] = None
    reason: Optional[str] = Field(None, max_length=255)
    status: Optional[AppointmentStatus] = None

class AppointmentOut(BaseModel):
    id: int
    patient_id: int
    appointment_time: datetime
    reason: Optional[str]
    status: AppointmentStatus
    created_at: datetime

    class Config:
        from_attributes = True

class PatientOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: Optional[str]
    created_at: datetime
    appointments: List[AppointmentOut] = []

    class Config:
        from_attributes = True
