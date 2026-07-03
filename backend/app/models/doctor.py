from app.database.db import Base
from sqlalchemy import Column, String, Integer, Float, ForeignKey, Enum as SQLEnum
from enum import Enum as PyEnum

class DoctorStatus(str, PyEnum):
    ACTIVE = 'active'
    INACTIVE = 'inactive'
    ON_LEAVE = "on_leave"

class WorkMode(str, PyEnum):
    ON_SITE= 'on_site'
    TELEMEDICINE = "telemedicine"






# SQLAlchemy Model
class Doctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key = True)
    user_id= Column(Integer, ForeignKey('users.id'))
    # basic info
    full_name = Column(String)
    age = Column(Integer)
    phone = Column(String)
    # professional info
    specialization = Column(String)
    title = Column(String, default='Junior')
    experience_years  = Column(Integer, default= 2)
    bio= Column(String)
    # status
    status = Column(SQLEnum(DoctorStatus), default= DoctorStatus.ACTIVE)
    work_mode = Column(SQLEnum(WorkMode), default= WorkMode.ON_SITE)
    # location
    wing = Column(String, default= 'WingB')
    room_number = Column(String, default="room214")

