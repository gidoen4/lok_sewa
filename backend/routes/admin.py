from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User, Roles
from backend.services.result_service import generate_result_pdf
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/results", tags=["Results"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    from jose import jwt
    from backend.utils.jwt import SECRET_KEY, ALGORITHM
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

# Search user by ID / roll number
@router.get("/search")
def search_user(user_id: int = Query(..., description="User ID to search"), db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user["role"] != Roles.admin.value:
        raise HTTPException(status_code=403, detail="Only admin can search users")
    
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": db_user.id, "name": f"{db_user.first_name} {db_user.last_name}", "email": db_user.email}

# Generate PDF result for a user
@router.get("/pdf")
def get_result_pdf(user_id: int = Query(..., description="User ID to generate PDF"), db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user["role"] != Roles.admin.value:
        raise HTTPException(status_code=403, detail="Only admin can generate PDF")
    
    file_path = generate_result_pdf(db, user_id)
    return {"message": "PDF generated successfully", "file_path": file_path}
