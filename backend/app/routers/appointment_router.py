from datetime import datetime, date, time

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.auth.role_checker import is_admin
from app.models.user import User
from app.database.db import get_db
from app.models.appointment import Appointment
from app.schemas.appointment_schema import AppointmentCreate
from app.models.appointment import AppointmentStatus
from app.models.doctor import Doctor
from app.models.patient import Patient


router = APIRouter(prefix="/appointment", tags=["appointments"])


@router.get("/today")
def get_today_timeline(db: Session = Depends(get_db),
                       doctor_id: int | None = None,
                       patient_id: int | None = None
                       ):
    today = date.today()
    start_of_day = datetime.combine(today, time.min)
    end_of_day = datetime.combine(today, time.max)

    query = db.query(Appointment, Doctor.full_name.label("doctor_name"),
                     Patient.full_name.label("patient_name"), ).join(Doctor, Doctor.id == Appointment.doctor_id) \
        .join(Patient, Patient.id == Appointment.patient_id) \
        .filter(
        Appointment.appointment_date >= start_of_day,
        Appointment.appointment_date <= end_of_day
    )

    if doctor_id:
        query = query.filter(Appointment.doctor_id == doctor_id)

    if patient_id:
        query = query.filter(Appointment.patient_id == patient_id)
    results = query.order_by(Appointment.appointment_date).all()

    return [
        {
            "id": appt.id,
            "appointment_date": appt.appointment_date,
            "type": appt.type,
            "specialization": appt.specialization,
            "status": appt.status,
            "notes": appt.notes,
            "doctor_id": appt.doctor_id,
            "doctor_name": doctor_name,
            "patient_id": appt.patient_id,
            "patient_name": patient_name,
        }
        for appt, doctor_name, patient_name in results
    ]


@router.post("")
async def create_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    # Same-day booking validation
    if appointment.appointment_date.date() == date.today():
        if datetime.now().time() > time(14, 0):
            raise HTTPException(
                status_code=400,
                detail="Same-day bookings are allowed only until 2:00 PM."
            )
    db_appointment = Appointment(
        **appointment.model_dump()

    )
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)

    return db_appointment

@router.get("/status-counts")
def get_appointment_status_counts(
    db: Session = Depends(get_db)
):
    counts={
        status.value: 0
        for status in AppointmentStatus
    }
    result = (
        db.query(
            Appointment.status,
            func.count(Appointment.id).label("count")
        )
        .group_by(Appointment.status)
        .all()
    )

    for status, count in result:
        counts[status.value] = count

    return counts