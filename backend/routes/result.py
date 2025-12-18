from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.result import Result
from backend.models.user import User, Roles
from backend.utils.jwt import jwt
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

router = APIRouter(prefix="/results", tags=["Results"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# Pydantic schema
class ResultCreate(BaseModel):
    user_id: int
    exam_score: int
    grade: str

def get_current_user(token: str = Depends(oauth2_scheme)):
    from jose import jwt as jose_jwt
    from backend.utils.jwt import SECRET_KEY, ALGORITHM
    try:
        payload = jose_jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

# Admin publishes result
@router.post("/publish")
def publish_result(result: ResultCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user["role"] != Roles.admin.value:
        raise HTTPException(status_code=403, detail="Only admin can publish results")
    
    new_result = Result(**result.dict())
    db.add(new_result)
    db.commit()
    db.refresh(new_result)
    return new_result

# User views their result
@router.get("/my")
def get_my_result(db: Session = Depends(get_db), user=Depends(get_current_user)):
    results = db.query(Result).filter(Result.user_id == user["user_id"]).all()
    if not results:
        raise HTTPException(status_code=404, detail="No results found")
    return results
