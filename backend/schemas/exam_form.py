from pydantic import BaseModel, EmailStr
from enum import Enum

class Gender(str, Enum):
    male = "Male"
    female = "Female"
    other = "Other"

class LanguageEnum(str, Enum):
    english = "English"
    nepali = "Nepali"
    hindi = "Hindi"

class OccupationEnum(str, Enum):
    government = "Government"
    private = "Private"
    self_employed = "Self Employed"
    student = "Student"
    unemployed = "Unemployed"

class MarriageStatusEnum(str, Enum):
    married = "Married"
    single = "Single"
    divorced = "Divorced"

class PhysicalDisorderEnum(str, Enum):
    yes = "Yes"
    no = "No"

# --------------------------
# Schema for creating an exam form
# --------------------------
class ExamFormCreate(BaseModel):
    first_name: str
    middle_name: str | None
    last_name: str
    dob_ac: str
    dob_bc: str
    gender: Gender
    father_name: str
    mother_name: str
    grandfather_name: str
    spouse_name: str | None
    citizen_number: str
    issue_district: str
    issue_date: str
    email: EmailStr
    phone: str
    caste: str | None
    religion: str | None
    marriage_status: MarriageStatusEnum | None
    language: LanguageEnum
    occupation: OccupationEnum
    physical_disorder: PhysicalDisorderEnum | None

# --------------------------
# Schema for reading exam form
# --------------------------
class ExamFormRead(ExamFormCreate):
    id: int
    user_id: int

    model_config = {
        "from_attributes": True  # Pydantic v2 replacement for orm_mode
    }
