from datetime import datetime, timedelta
from jose import jwt

SECRET_KEY="super-secret-key"
ALGORITHM= "HS256"

def create_access_token(user_id: int, email: str, role: str):
    payload= {
        "sub": str(user_id),
        "email": email,
        "role": role,
        "exp":datetime.utcnow()+ timedelta(hours=12)
    }

    return jwt.encode(payload, SECRET_KEY, algorithm= ALGORITHM)



