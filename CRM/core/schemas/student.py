from pydantic import BaseModel, Field, EmailStr
from decimal import Decimal
from datetime import datetime
from typing import Annotated

##################################
class StudentBase(BaseModel):
    first_name: str
    last_name: str | None = None
    email: EmailStr | None = None
    phone: Annotated[str, Field(pattern=r"^\+?[0-9\- ]{7,20}$")] | None = None
    status: str | None = None

class StudentCreate(StudentBase):
    pass

class StudentGet(StudentBase):
    id: int
    class Config:
        orm_mode = True

class StudentUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    status: str | None = None

###################################
class StudentCRMBase(BaseModel):
    student_id: int
    assigned_teacher: int
    adress: str | None = None
    birthday: datetime | None = None
    grade: str | None = None
    source_id: int | None = None

class StudentCRMCreate(StudentCRMBase):
    pass

class StudentCRMGet(StudentCRMBase):
    id: int
    class Config:
        orm_model = True

class StudentCRMUpdate(BaseModel):
    student_id: int | None = None
    assigned_teacher: int | None = None
    adress: str | None = None
    birthday: datetime | None = None
    grade: str | None = None
    source_id: int | None = None

##########################################
class TeacherBase(BaseModel):
    first_name: str
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    status: str | None = None

class TeacherCreate(TeacherBase):
    pass

class TeacherGet(TeacherBase):
    id: int
    class Config:
        orm_mode = True

class TeacherUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    status: str | None = None

##########################################
class SourceBase(BaseModel):
    name: str

class SourceCreate(SourceBase):
    pass

class SourceGet(SourceBase):
    id: int
    class Confing:
        orm_mode = True

class SourceUpdate(BaseModel):
    name: str | None = None

########################################
class StudentNoteBase(BaseModel):
    student_id: int
    author: str | None = None
    text: Annotated[str,Field(min_length=10, max_length=120)]

class StudentNoteCreate(StudentNoteBase):
    pass

class StudentNoteGet(StudentNoteBase):
    id:int
    class Config:
        orm_mode = True

class StudentNoteUpdate(BaseModel):
    student_id: int|None=None
    author: str|None=None
    text: Annotated[str,Field(min_length=10, max_length=120)]|None=None

#########################################
class StudentBalanceBase(BaseModel):
    student_id: int
    balance: Annotated[Decimal,Field(max_digits=5,decimal_places=2)]

class StudentBalanceCreate(StudentBalanceBase):
    pass

class StudentBalanceGet(StudentBalanceBase):
    id:int
    class Config:
        orm_mode = True

class StudentBalanceUpdate(BaseModel):
    student_id: int|None=None
    balance: Annotated[Decimal,Field(max_digits=5,decimal_places=2)]|None=None

########################################
class PaymentBase(BaseModel):
    student_id: int
    amount: Annotated[Decimal,Field(gt=0,max_digits=5,decimal_places=2)]
    date: datetime
    method: str
    status: str
    comment: Annotated[str,Field(max_length=120)]|None=None

class PaymentCreate(PaymentBase):
    pass

class PaymentGet(PaymentBase):
    id:int
    class Config:
        orm_mode = True

class PaymentUpdate(BaseModel):
    student_id: int|None=None
    amount: Annotated[Decimal,Field(gt=0,max_digits=5,decimal_places=2)]|None=None
    date: datetime|None=None
    method: str|None=None
    status: str|None=None
    comment: Annotated[str,Field(max_length=120)]|None=None

########################################
class LessonBase(BaseModel):
    student_id: int
    teacher_id: int
    start: datetime
    end: datetime
    status: str

class LessonCreate(LessonBase):
    pass

class LessonGet(LessonBase):
    id:int
    class Config:
        orm_mode = True

class LessonUpdate(BaseModel):
    student_id: int|None=None
    teacher_id: int|None=None
    start: datetime|None=None
    end: datetime|None=None
    status: str|None=None