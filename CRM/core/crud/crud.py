from datetime import date, datetime 
from sqlalchemy import Date,DateTime
from sqlalchemy.orm import Session
from core.models.student import Student, StudentCRM, Source, StudentNote, StudentBalance, Payment, Lesson, Teacher

class CRUDBase:
    model = None

    def __init__(self):
        if self.model is None:
            raise ValueError("CRUDBase requires model")

    def create(self,db:Session,data:dict):
        obj = Utils.model_from_json(self.model,data)
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj
    
    def create_bulk(self,db:Session, data:list[dict]):
        objs=[Utils.model_from_json(self.model,item) for item in data]
        db.add_all(objs)
        db.commit()
        for obj in objs:
           db.refresh(obj)
        return objs
    
    def get(self, db:Session, id:int):
        obj = db.get(self.model,id)
        if obj is None:
            raise ValueError(f"{self.model.__name__} with id='{id}' not found")
        return obj
    
    def delete(self,db:Session,id:int):
        obj=self.get(db,id)
        db.delete(obj)
        db.commit()
        return obj
    
    def update(self, db:Session,id:int,obj_in:dict):
        obj=self.get(db,id)
        for key,value in (obj_in).items():
            if getattr(obj,key)!=value:
                print('bla')
                setattr(obj,key,value)
        db.commit()
        return obj


class Utils:
    @staticmethod
    def model_from_json(model, data: dict):
        columns = {c.name:c for c in model.__table__.columns}

        filtered ={}
        for key, value in data.items():
            if key not in columns:
                continue
            col = columns[key]
            if isinstance(col.type, Date|DateTime):
                if isinstance(value,str):
                    try:
                        value=datetime.fromisoformat(value)
                    except Exception:
                        value=None
            filtered[key]=value
       
        return model(**filtered)


class CRUDStudent(CRUDBase):
    model = Student

class CRUDStudentCRM(CRUDBase):
    model = StudentCRM

class CRUDStudentNote(CRUDBase):
    model = StudentNote

class CRUDSource(CRUDBase):
    model = Source

class CRUDStudentBalance(CRUDBase):
    model = StudentBalance

class CRUDPayment(CRUDBase):
    model = Payment

class CRUDTeacher(CRUDBase):
    model = Teacher

class CRUDLesson(CRUDBase):
    model = Lesson