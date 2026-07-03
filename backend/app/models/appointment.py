from sqlalchemy import Column, String, Integer, DateTime,ForeignKey, Enum as SQLEnum
from app.database.db import Base
from enum import Enum as PyEnum


class AppointmentType(str, PyEnum):
    INTAKE_REVIEW = "intake_review"
    FOLLOW_UP = "follow_up"
    CONSULTATION = "consultation"

class Specialization(str, PyEnum):
    CARDIOLOGY = "cardiology"
    DERMATOLOGY = "dermatology"
    PEDIATRICS = "pediatrics"
    OPHTHALMOLOGY = "ophthalmology"

class AppointmentStatus(str, PyEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    WAITING= "waiting"
    NO_SHOW= "no_show"

class Appointment(Base):
    __tablename__ = 'appointments'

    id = Column(Integer, primary_key=True)

    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    appointment_date = Column(DateTime)
    type = Column(SQLEnum(AppointmentType), nullable=False)
    specialization= Column(SQLEnum(Specialization), nullable=False)
    notes= Column(String)
    status = Column(SQLEnum(AppointmentStatus), default=AppointmentStatus.WAITING)
