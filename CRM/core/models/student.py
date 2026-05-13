from sqlalchemy import (
    Column,Integer,String,Date,ForeignKey,Text)
from sqlalchemy.orm import relationship

from core.db.database import Base
from core.models.mixing import TimestampMixin,ORMReport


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
    student_crms=relationship("StudentCRM",back_populates="source")
    
    
class 