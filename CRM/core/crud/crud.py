from datetime import date, datetime 
from sqlalchemy import Date,DateTime
from sqlalchemy.orm import Session
from core.models.student import Student, StudentCRM, Source, StudentNote, StudentBalance, Payment, Lesson, Teacher
from core.schemas.student import (
    StudentCreate,StudentGet,StudentUpdate,
    StudentCRMCreate,StudentCRMGet,StudentCRMUpdate,
    SourceCreate,SourceGet,SourceUpdate,
    StudentNoteCreate,StudentNoteGet,StudentNoteUpdate,
    TeacherCreate,TeacherGet,TeacherUpdate,
    StudentBalanceCreate,StudentBalanceUpdate,StudentBalanceGet,
    PaymentCreate,PaymentGet,PaymentUpdate,
    LessonCreate,LessonGet,LessonUpdate
    )
from typing import Generic, TypeVar
from pydantic import BaseModel

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType",bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType",bound=BaseModel)
GetSchemaType = TypeVar("GetSchemaType",bound=BaseModel)


class CRUDBase(Generic[ModelType,CreateSchemaType,UpdateSchemaType,GetSchemaType]):

    def __init__(
        self,
        model:type[ModelType],
        create_schema: type[CreateSchemaType],
        update_schema: type[UpdateSchemaType],
        get_schema: type[GetSchemaType]
    ):
        self.model=model
        self.create_schema=create_schema
        self.update_schema=update_schema
        self.get_schema=get_schema

    def create(self,db:Session,data:dict|CreateSchemaType)->ModelType|None:
        if not isinstance(data,self.create_schema):
            data=self.create_schema(**data)

        obj = self.model(**data.model_dump())
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj
    
    def create_bulk(self,db:Session, data:list[dict]|list[CreateSchemaType])->list[ModelType]|None:
        if not isinstance(data[0],self.create_schema):
            data=[self.create_schema(**item) for item in data]

        objs=[self.model(**item.model_dump()) for item in data]
        db.add_all(objs)
        db.commit()
        for obj in objs:
           db.refresh(obj)
        return objs
    
    def get(self, db:Session, id:int)->ModelType|None:
        obj = db.get(self.model,id)
        if obj is None:
            raise ValueError(f"{self.model.__name__} with id='{id}' not found")
        return obj
    
    def delete(self,db:Session,id:int)->ModelType|None:
        obj=self.get(db,id)
        db.delete(obj)
        db.commit()
        return obj
    
    def update(self, db:Session,id:int,obj_in:dict|UpdateSchemaType)->ModelType|None:
        obj=self.get(db,id)
        if not isinstance(obj_in,self.update_schema):
           obj_in=self.update_schema(**obj_in)
        
        for key,value in obj_in.model_dump(exclude_unset=True).items():
            if getattr(obj,key)!=value:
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


CRUDStudent=CRUDBase[Student,StudentCreate,StudentUpdate,StudentGet](
    model = Student,
    create_schema=StudentCreate,
    get_schema=StudentGet,
    update_schema=StudentUpdate)

CRUDStudentCRM=CRUDBase[StudentCRM,StudentCRMCreate,StudentCRMUpdate,StudentCRMGet](
    model = StudentCRM,
    create_schema=StudentCRMCreate,
    get_schema=StudentGet,
    update_schema=StudentUpdate
)


CRUDStudentNote = CRUDBase[StudentNote,StudentNoteCreate,StudentNoteUpdate,StudentNoteGet](
    model=StudentNote,
    create_schema=StudentNoteCreate,
    update_schema=StudentNoteUpdate,
    get_schema=StudentNoteGet
)
CRUDSource = CRUDBase[Source,SourceCreate,SourceUpdate,SourceGet](
    model=Source,
    create_schema=SourceCreate,
    update_schema=SourceUpdate,
    get_schema=SourceGet
)
CRUDStudentBalance = CRUDBase[StudentBalance,StudentBalanceCreate,StudentBalanceUpdate,StudentBalanceGet](
    model=StudentBalance,
    create_schema=StudentBalanceCreate,
    update_schema=StudentBalanceUpdate,
    get_schema=StudentBalanceGet
)

CRUDPayment = CRUDBase[Payment,PaymentCreate,PaymentUpdate,PaymentGet](
    model=Payment,
    create_schema=PaymentCreate,
    update_schema=PaymentUpdate,
    get_schema=PaymentGet
)

CRUDTeacher = CRUDBase[Teacher,TeacherCreate,TeacherUpdate,TeacherGet](
    model=Teacher,
    create_schema=TeacherCreate,
    update_schema=TeacherUpdate,
    get_schema=TeacherGet
)

CRUDLesson = CRUDBase[Lesson,LessonCreate,LessonUpdate,LessonGet](
    model=Lesson,
    create_schema=LessonCreate,
    update_schema=LessonUpdate,
    get_schema=LessonGet
)