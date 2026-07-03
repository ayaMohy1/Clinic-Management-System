from pydantic import BaseModel

class DoctorCreate(BaseModel):
    full_name: str
    phone: str
    age: int
    specialization:str



# Pydantic Model
class DoctorResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    age: int
    specialization:str
    title: str
    experience_years: int
    bio: str
    status: str
    work_mode: str
    wing: str
    room_number: str

    class Config:
        from_attributes = True





# make field optional so that we can only update the fields present in the request body
class DoctorUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    age: int | None = None
    specialization: str | None = None
    title: str | None = None
    experience_years: int | None = None
    bio: str | None = None
    status: str | None = None
    work_mode: str | None = None
    wing: str | None = None
    room_number: str | None = None
