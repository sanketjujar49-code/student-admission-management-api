
from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    phone: str = Field(..., pattern=r"^[0-9]{10}$")
    course: str = Field(..., min_length=1)
    year: int = Field(..., ge=1, le=4)
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    course: str
    year: int

    model_config = ConfigDict(from_attributes=True)