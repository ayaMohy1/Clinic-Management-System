from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.auth.role_checker import is_admin, is_doctor
from app.models.doctor import Doctor
from app.models.user import User
from app.database.db import get_db
from app.schemas.doctor_schema import DoctorResponse, DoctorCreate, DoctorUpdate

router= APIRouter(prefix="/doctor", tags= ["Doctor"])

@router.get("/all", response_model=list[DoctorResponse])
async def get_all_doctors(db: Session = Depends(get_db)):
    doctors= db.query(Doctor).all()
    return doctors


@router.get("/{doctor_id}/")
async def get_doctor(doctor_id:int, db: Session= Depends(get_db))-> DoctorResponse:
    doctor_db= db.query(Doctor).filter(Doctor.id == doctor_id).first() #Hero [type]
    if not doctor_db:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Doctor not found")

    return DoctorResponse.model_validate(doctor_db)


# create new doctor model
@router.post("/", response_model=DoctorResponse)
async def create(
    doctor: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(is_admin),
):
    doctor_created= Doctor(
        user_id=current_user.id,
        **doctor.model_dump()
    )

    db.add(doctor_created)
    db.commit()
    db.refresh(doctor_created)

    return doctor_created



@router.patch("/{doctor_id}/", response_model=DoctorResponse)
async def update_doctor(doctor_id:int, doctor: DoctorUpdate, db: Session = Depends(get_db)):
    doctor_db= db.get(Doctor,doctor_id)
    if not doctor_db:
        raise HTTPException(status_code=404, detail="Doctor not found")

    update_data = doctor.model_dump(exclude_unset=True) # python dict
    for field, value in update_data.items():
        setattr(doctor_db, field, value)

    db.commit()
    db.refresh(doctor_db)

    return doctor_db




