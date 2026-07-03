from fastapi import  APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database.db import get_db
from app.models.patient import Patient
from app.schemas.patient_schema import PatientResponse,PatientCreate,PatientUpdate
from fastapi import HTTPException

router = APIRouter(prefix= "/patient", tags= ["Patient"])


@router.get("/all", response_model= list[PatientResponse])
async def get_all_patients(db: Session= Depends(get_db)):
    patients= db.query(Patient).all()
    return patients


@router.get("/{patient_id}/", response_model=PatientResponse)
async def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient_db= db.get(Patient,patient_id)
    if not patient_db:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient_db



@router.post("/", response_model= PatientResponse)
async def create(patient: PatientCreate, db: Session = Depends(get_db)):
    db_patient= Patient(
        full_name=patient.full_name,
        phone=patient.phone,
        address=patient.address,
        age=patient.age,
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient

@router.put("/{patient_id}/")
async def update(patient_id: int, patient: PatientUpdate, db: Session = Depends(get_db)):
    db_patient= db.query(Patient).filter(Patient.id == patient_id).first()

    db_patient.full_name = patient.full_name
    db_patient.phone = patient.phone
    db_patient.address = patient.address
    db_patient.age = patient.age

    db.commit()
    db.refresh(db_patient)
    return db_patient


@router.delete("/{patient_id}/")
async def delete(patient_id: int, db: Session = Depends(get_db)):
    db_patient= db.query(Patient).get(patient_id)
    db.delete(db_patient)
    db.commit()
    return {
        "message": "Patient deleted successfully"
    }

