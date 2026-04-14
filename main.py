from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import model

import models
import crud
import myschemas 

from database import engine, base, sessionlocal

app = FastAPI()

base.metadata.create_all(bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/predict")
def predict(hours: int):
    result = model.predict_grade(hours)
    return {"prediction": result}

@app.post("/students", response_model=myschemas.student_response)
def create_student(student: myschemas.student_create, db: Session = Depends(get_db)):
    return crud.create_student(db, student.name, student.grades)

@app.get("/students", response_model=list[myschemas.student_response])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@app.get("/students/{id}", response_model=myschemas.student_response)
def read_student(id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, id)
    if not student:
        raise HTTPException(status_code=404, detail="Not found")
    return student