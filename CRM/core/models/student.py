from sqlalchemy import (
    Column,Integer,String,Date,ForeignKey,Text,Numeric,DateTime)
from sqlalchemy.orm import relationship
from core.db.database import Base
from enum import Enum
import json
from datetime import datetime, date

from sqlalchemy import Column, DateTime, func

class AlchemyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return super().default(obj)

class TimestampMixin:
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(), onupdate=func.now())

class ORMReport:
     def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
     def report(self):
         object_json = json.dumps(
             ORMReport.to_dict(self),
             ensure_ascii=False,
             indent=4,
             cls=AlchemyEncoder
         )
         print(object_json)

class Student(Base,TimestampMixin,ORMReport):
    __tablename__="students"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    first_name=Column(String,nullable=False)
    last_name=Column(String,nullable=True)
    email=Column(String, unique=True, nullable=True)
    phone=Column(String, nullable=True)
    status=Column(String,nullable=True)
    crm = relationship("StudentCRM", back_populates="student",cascade="all, delete-orphan",uselist=False)
    
class StudentCRM(Base,TimestampMixin,ORMReport):
    __tablename__="student_crm"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer, ForeignKey("students.id"), unique=True, nullable=False)
    adress=Column(String, nullable=True)
    birthday=Column(Date, nullable=True)
    grade=Column(String, nullable=True)
    notes=Column(Text,nullable=True)
    
    source_id=Column(Integer, ForeignKey("source.id"), nullable=True)
    
    student=relationship("Student", back_populates="crm")
    source=relationship("Source")
    
class Source(Base):
    __tablename__="source"
    
    id=Column(Integer,primary_key=True)
    name = Column(String, nullable=False)
    
    #student_crms=relationship("StudentCRM",back_populates="source")
    
    
    