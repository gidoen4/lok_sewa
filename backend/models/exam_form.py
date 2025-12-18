from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base
import enum

# Gender Enum
class Gender(enum.Enum):
    male = "Male"
    female = "Female"
    other = "Other"

# New Enums
class LanguageEnum(str, enum.Enum):
    english = "English"
    nepali = "Nepali"
    hindi = "Hindi"

class OccupationEnum(str, enum.Enum):
    government = "Government"
    private = "Private"
    self_employed = "Self Employed"
    student = "Student"
    unemployed = "Unemployed"

class MarriageStatusEnum(str, enum.Enum):
    married = "Married"
    single = "Single"
    divorced = "Divorced"

class PhysicalDisorderEnum(str, enum.Enum):
    yes = "Yes"
    no = "No"

# ExamForm model
class ExamForm(Base):
    __tablename__ = "exam_forms"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    first_name = Column(String)
    middle_name = Column(String)
    last_name = Column(String)
    dob_ac = Column(String)
    dob_bc = Column(String)
    gender = Column(Enum(Gender))
    father_name = Column(String)
    mother_name = Column(String)
    grandfather_name = Column(String)
    spouse_name = Column(String, nullable=True)
    citizen_number = Column(String)
    issue_district = Column(String)
    issue_date = Column(String)
    email = Column(String)
    phone = Column(String)
    caste = Column(String, nullable=True)
    religion = Column(String, nullable=True)
    marriage_status = Column(Enum(MarriageStatusEnum), nullable=True)
    language = Column(Enum(LanguageEnum))
    occupation = Column(Enum(OccupationEnum))
    physical_disorder = Column(Enum(PhysicalDisorderEnum), nullable=True)

    user = relationship("User", back_populates="exam_forms")
