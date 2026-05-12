from core.models.student import Student, Source, StudentCRM
from sqlalchemy.orm import Session
from sqlalchemy import select
from core.db.database import SessionLocal
from core.crud.utils import Utils

class CRUDStudent_crm:
    @staticmethod
    def create_crm(db: Session, data:dict):
        data=Utils.model_from_json(StudentCRM,data)
        db.add(data)
        db.commit()
        return 

    @staticmethod
    def get_crm(db: Session, id:int):
        return db.query(StudentCRM).filter(StudentCRM.id==id).first()

    @staticmethod
    def delete_crm(db: Session, id:int):
        crm=db.query(StudentCRM).filter(StudentCRM.id==id).first()
        db.delete(crm)
        db.commit()
        return crm

    @staticmethod
    def update_crm(db: Session, id:int, crm_in:dict ):
        crm=db.query(StudentCRM).filter(StudentCRM.id==id).first()
        for key, value in crm_in.items():
            setattr(crm,key,value)
            db.commit()
        return crm