from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.quiz import Quiz
from fastapi.security import OAuth2PasswordBearer
from backend.utils.jwt import jwt
from pydantic import BaseModel


router = APIRouter(prefix="/quiz", tags=["Quiz"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    from jose import jwt as jose_jwt
    from backend.utils.jwt import SECRET_KEY, ALGORITHM
    try:
        payload = jose_jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

# List all quiz questions
@router.get("/all")
def list_quizzes(db: Session = Depends(get_db), user=Depends(get_current_user)):
    quizzes = db.query(Quiz).all()
    return quizzes

# Submit quiz answer and check correctness
class QuizAnswer(BaseModel):
    quiz_id: int
    selected_option: str

@router.post("/submit")
def submit_quiz(answer: QuizAnswer, db: Session = Depends(get_db), user=Depends(get_current_user)):
    quiz = db.query(Quiz).filter(Quiz.id == answer.quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    
    correct = quiz.correct_option == answer.selected_option
    return {"quiz_id": quiz.id, "correct": correct}
