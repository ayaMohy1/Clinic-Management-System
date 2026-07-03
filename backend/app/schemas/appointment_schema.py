from datetime import datetime

from pydantic import BaseModel


class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: datetime
    type : str
    specialization: str
    notes: str | None = None
    status: str



class AppointmentResponse(BaseModel):
    id: int
    doctor_id: int
    patient_id: int
    appointment_date: datetime
    type : str
    specialization: str
    notes: str | None = None
    status: str
