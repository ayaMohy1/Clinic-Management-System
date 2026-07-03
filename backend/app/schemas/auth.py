from pydantic import BaseModel
from pydantic import EmailStr

class LoginCreate(BaseModel):
    email: EmailStr
    password: str



class RegisterCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
