from pydantic import BaseModel

# Schema for creating a quiz question (admin only)
class QuizCreate(BaseModel):
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str

# Schema for reading quiz questions (users)
class QuizRead(BaseModel):
    id: int
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str

    class Config:
        orm_mode = True

# Schema for submitting quiz answer
class QuizAnswer(BaseModel):
    quiz_id: int
    selected_option: str
