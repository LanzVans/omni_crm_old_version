from core.models.student import Student, Source, StudentCRM
from sqlalchemy.orm import Session
from sqlalchemy import select
from core.db.database import SessionLocal


class ServicesStudents:
    def 