from fpdf import FPDF
from backend.models.result import Result
from backend.models.user import User
from sqlalchemy.orm import Session

def generate_result_pdf(db: Session, user_id: int) -> str:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise Exception("User not found")
    
    result = db.query(Result).filter(Result.user_id == user_id).first()
    if not result:
        raise Exception("Result not found")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Loksewa Exam Result", ln=True, align="C")
    
    pdf.set_font("Arial", "", 12)
    pdf.ln(10)
    pdf.cell(0, 10, f"Name: {user.first_name} {user.last_name}", ln=True)
    pdf.cell(0, 10, f"User ID / Roll: {user.id}", ln=True)
    pdf.cell(0, 10, f"Score: {result.exam_score}", ln=True)
    pdf.cell(0, 10, f"Grade: {result.grade}", ln=True)
    
    file_path = f"results/result_{user.id}.pdf"
    pdf.output(file_path)
    return file_path
