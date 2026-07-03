
from fastapi import Depends, HTTPException

from app.auth.dependencies import get_current_user

def is_admin(current_user=Depends(get_current_user)):
    if current_user.role == "ADMIN":
        return current_user
    raise HTTPException(
        status_code=403,
        detail="Admins only",
    )


def is_doctor(current_user=Depends(get_current_user)):
    if current_user.role == "DOCTOR":
        return current_user
    raise HTTPException(
        status_code=403,
        detail="Doctors only",
    )
