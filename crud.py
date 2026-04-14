import models

def create_student(db, name, grades):
    student = models.student(name=name, grades=grades)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def get_students(db):
    return db.query(models.student).all()

def get_student(db, id):
    return db.query(models.student).filter(models.student.id == id).first()

def delete_student(db, student):
    db.delete(student)
    db.commit()