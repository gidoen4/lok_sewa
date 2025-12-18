from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.exam_form import ExamFormCreate, ExamFormRead
from backend.models.exam_form import ExamForm
from fastapi.security import OAuth2PasswordBearer
from backend.utils.jwt import SECRET_KEY, ALGORITHM
from jose import jwt as jose_jwt

router = APIRouter(prefix="/exam", tags=["Exam"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jose_jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload  # contains user_id and role
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/submit", response_model=ExamFormRead)
def submit_exam(
    form: ExamFormCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    # Make sure the token contains user_id
    if "user_id" not in user:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    new_form = ExamForm(**form.dict(), user_id=user["user_id"])
    db.add(new_form)
    db.commit()
    db.refresh(new_form)
    return new_form
