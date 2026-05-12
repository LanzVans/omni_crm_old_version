from core.models.student import Student, Source, StudentCRM
from sqlalchemy.orm import Session
from sqlalchemy import select
from core.db.database import SessionLocal
from core.crud.utils import Utils

class CRUDStudent:
    @staticmethod
    def model_from_json(model, data: dict):
        columns = {c.name for c in model.__table__.columns}
        filtered = {k: v for k,v in data.items() if k in columns}
        return model(**filtered)
    
    @staticmethod
    def create(db:Session,data:dict):
        student = Utils.model_from_json(Student,data)
        db.add(student)
        db.commit()
        db.refresh(student)
        
    @staticmethod
    def create_bulk(db:Session,data:list):
        try:
            objects=[Utils.model_from_json(Student,item) for item in data]
            db.add_all(objects)
            db.commit()    
            return {"inserted: ", len(objects)}
        except Exception as e:
            db.rollback()
            return {"inserted:" ,0, "errors" ,[str(e)]}
    
    @staticmethod
    def get(db:Session,id: int):
        return db.query(Student).filter(Student.id==id).first()        
    
    @staticmethod
    def get_all(db:Session,skip:int=0,limit:int=100):
        return db.query(Student).offset(skip).limit(limit).all()
        
    def delete(db:Session, id:int):
        student=db.query(Student).filter(Student.id==id).first()
        db.delete(student)
        db.commit()
        return student
    
    def update(db:Session, id:int, student_in:dict):
        student=db.query(Student).filter(Student.id==id).first()
        for key, value in student_in.items():
            setattr(student,key,value)
        db.commit()
        return student