from core.models.student import Student, Source, StudentCRM
from core.db.database import SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy import select
from CRM.core.crud.student import CRUDStudent

class ServicesStudents:
    @staticmethod
    def create_student():
        pass