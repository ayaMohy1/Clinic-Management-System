from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.models.doctor import Doctor
from app.schemas.auth import LoginCreate, RegisterCreate
from app.models.user import User
from app.auth.hashing import verify_password, hash_password
from app.auth.jwt_handler import create_access_token
from app.database.db import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login(userdata: LoginCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email==userdata.email ).first()

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    valid = verify_password(userdata.password, db_user.hashed_password)

    if not valid:
        raise HTTPException(status_code=400, detail="User not found")

    token = create_access_token(db_user.id, db_user.email, db_user.role)
    return {
        "access_token": token,
        "token_type": "bearer",
    }


# register( create account)
@router.post("/register")
async def register(userdata: RegisterCreate, db: Session = Depends(get_db)):
    user_exist = db.query(User).filter(User.email == userdata.email).first()

    if user_exist:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        username=userdata.username,
        email=userdata.email,
        hashed_password=hash_password(userdata.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully"
    }


@router.get("/me")
async def get_my_profile(db: Session = Depends(get_db), current_user: User =Depends(get_current_user)):
    doctor = db.query(Doctor).filter(Doctor.user_id == current_user.id).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor profile not found")

    return doctor