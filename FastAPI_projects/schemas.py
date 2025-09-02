from pydantic import BaseModel
from typing import Optional

# --- Пацієнти ---
class PatientBase(BaseModel):
    full_name: str
    birth_date: str
    diagnosis: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientOut(PatientBase):
    id: int
    class Config:
        from_attributes = True


# --- Лікарі ---
class DoctorBase(BaseModel):
    full_name: str
    specialization: str
    phone: Optional[str] = None

class DoctorCreate(DoctorBase):
    pass

class DoctorOut(DoctorBase):
    id: int
    class Config:
        from_attributes = True


# Прийоми
class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    date: str
    conclusion: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentOut(AppointmentBase):
    id: int
    class Config:
        from_attributes = True
