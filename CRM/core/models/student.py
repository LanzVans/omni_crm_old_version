from sqlalchemy import (
    Column,Integer,Numeric,String,Date,DateTime,ForeignKey,Text,func)
from sqlalchemy.orm import relationship
from datetime import datetime, date
from core.db.database import Base
from core.models.mixing import TimestampMixin,ORMReport


class Actor:
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    first_name=Column(String,nullable=False)
    last_name=Column(String,nullable=True)
    email=Column(String, unique=True, nullable=True)
    phone=Column(String, nullable=True)
    status=Column(String,nullable=True)

class Student(Base,Actor,TimestampMixin,ORMReport):
    __tablename__="students"

   
    notes=relationship("StudentNote",back_populates="student")
    student_crm = relationship("StudentCRM", back_populates="student",cascade="all, delete-orphan",uselist=False)
    balance = relationship("StudentBalance", back_populates="student",cascade="all, delete-orphan",uselist=False )
    payments = relationship("Payment",back_populates="student",cascade="all, delete-orphan",uselist=True)
    lessons = relationship("Lesson",back_populates="student")

class StudentCRM(Base,TimestampMixin,ORMReport):
    __tablename__="student_crm"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer, ForeignKey("students.id"), unique=True, nullable=False)
    assigned_teacher=Column(Integer,ForeignKey("teachers.id"), nullable=False)
    adress=Column(String, nullable=True)
    birthday=Column(Date, nullable=True)
    grade=Column(String, nullable=True) 
    source_id=Column(Integer, ForeignKey("source.id"), nullable=True)
    
    student=relationship("Student", back_populates="student_crm")
    teacher=relationship("Teacher",back_populates="student_crm")
    source=relationship("Source",back_populates="student_crm")
    
class Source(Base,ORMReport):
    __tablename__="source"
    id=Column(Integer,primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)

    student_crm=relationship("StudentCRM",back_populates="source")
    

class StudentNote(Base,TimestampMixin,ORMReport):
    __tablename__="student_notes"

    id=Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer,ForeignKey("students.id"),nullable=False)
    author = Column(String,nullable=True)
    text = Column(Text,nullable=False)

    student= relationship("Student", back_populates="notes")


class StudentBalance(Base,ORMReport):
    __tablename__ ="student_balances"

    id=Column(Integer,primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer,ForeignKey("students.id"), nullable=False)
    balance=Column(Numeric,nullable=False)
    updated_at=Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now())

    student=relationship("Student",back_populates="balance")


class Payment(Base,ORMReport):
    __tablename__="payments"

    id=Column(Integer,primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer, ForeignKey("students.id"),nullable=False)
    amount = Column(Numeric,nullable=False)
    date = Column(DateTime(timezone=True),server_default=func.now())
    method = Column(String,nullable=False)
    status = Column(String,nullable=False)
    comment = Column(Text,nullable=True)

    student=relationship("Student",back_populates='payments')


class Teacher(Base,Actor,ORMReport,TimestampMixin):
    __tablename__="teachers"

    student_crm=relationship("StudentCRM",back_populates="teacher")

    lessons = relationship("Lesson",back_populates="teacher")
    @property
    def direct_students(self):
        return [crm.student for crm in self.students]



class Lesson(Base,ORMReport):
    __tablename__="lessons"

    id=Column(Integer,primary_key=True, index=True, autoincrement=True)
    student_id=Column(Integer,ForeignKey("students.id"),nullable=False)
    teacher_id=Column(Integer,ForeignKey("teachers.id"),nullable=False)
    start = Column(DateTime(timezone=True), nullable=False)
    end = Column(DateTime(timezone=True), nullable=False)
    status = Column(String,nullable=True)

    student = relationship("Student",back_populates="lessons")
    teacher = relationship("Teacher",back_populates="lessons")