from app.database.db import Base
from sqlalchemy import Column, String, Integer, Float, ForeignKey


class Patient(Base):
    __tablename__ = "patients"

    id= Column(Integer, primary_key= True)
    user_id = Column(Integer, ForeignKey('users.id'))
    full_name= Column(String)
    age= Column(Float)
    phone = Column(String)
    address = Column(String)
    blood_type = Column(String)


