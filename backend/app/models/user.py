from sqlalchemy import Column, String, Integer, Boolean
from app.database.db import Base

class User(Base):
    __tablename__= "users"

    id= Column(Integer, primary_key= True)
    username= Column(String, unique= True)
    email= Column(String, unique= True)
    hashed_password= Column(String)
    role= Column(String, default="ADMIN")
    is_active= Column(Boolean, default= True)

    