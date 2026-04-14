from pydantic import BaseModel

class student_create(BaseModel):
    name: str
    grades: int

class student_response(BaseModel):
    id: int
    name: str
    grades: int

    class Config:
        from_attributes = True