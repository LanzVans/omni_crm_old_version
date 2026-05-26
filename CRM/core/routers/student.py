from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from core.db.database import get_db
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
from core.crud.crud import CRUDStudent

router = APIRouter(prefix="/students",tags=["Students"])
@router.post("/",response_model=StudentCreate)
def create_student (student_in:StudentCreate, db:Session=Depends(get_db)):
    return CRUDStudent.create(db,student_in)

@router.get("/{student_id}",response_model=StudentGet)
def get_student(student_id:int,db:Session = Depends(get_db)):
    student = CRUDStudent.get(db,student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.delete("/{student_id}",response_model=StudentGet)
def delete_student(student_id:int, db:Session=Depends(get_db)):
    deleted=CRUDStudent.delete(db,student_id)
    return deleted

@router.patch("/{student_id}",response_model=StudentUpdate)
def update_student(student_id:int,student_in:StudentUpdate,db:Session=Depends(get_db)):
    updated=CRUDStudent.update(db,student_id,student_in)
    return updated

######################################################################################

