from pydantic import  BaseModel


class PatientCreate(BaseModel):
    full_name: str
    phone: str
    age: int
    address: str

class PatientUpdate(BaseModel):
    full_name: str
    phone: str
    age: int
    address: str

class PatientResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    age: int
    address: str

    class Config:
        from_attributes = True


