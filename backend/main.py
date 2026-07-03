import os
import time

from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from sqlalchemy.exc import OperationalError

from app.database.db import Base
from app.database.db import engine
from app.routers.auth import router as auth_router
from app.routers.patient_router import router as patient_router
from app.routers.doctor_router import router as doctor_router
from app.routers.appointment_router import router as appointment_router


DEFAULT_CORS_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

cors_origins = os.getenv("CORS_ORIGINS", "")
allowed_origins = [
    origin.strip()
    for origin in cors_origins.split(",")
    if origin.strip()
] or DEFAULT_CORS_ORIGINS

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def create_tables() -> None:
    for attempt in range(15):
        try:
            Base.metadata.create_all(bind=engine)
            return
        except OperationalError:
            if attempt == 14:
                raise
            time.sleep(2)


app.include_router(auth_router)
app.include_router(patient_router)
app.include_router(doctor_router)
app.include_router(appointment_router)
# @app.get("/")
# def read_root():
#     return {"Hello": "World"}
