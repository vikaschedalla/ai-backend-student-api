from sqlalchemy import Column,Integer,String
from database import base

class student(base):
    __tablename__ = "students"
    id = Column(Integer,primary_key = True,index = True)
    name = Column(String)
    grades = Column(Integer)