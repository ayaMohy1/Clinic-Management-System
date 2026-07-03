from datetime import datetime, time
from sqlalchemy.orm import Session
from app.models.appointment import Appointment

def can_add_appointment(
        db: Session,
        doctor_id: int,
        appointment_date: datetime
):
    today = datetime.today()


