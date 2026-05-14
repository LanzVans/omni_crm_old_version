from core.db.database import SessionLocal
from core.crud.crud import (
    CRUDStudent,CRUDStudentCRM,CRUDStudentBalance,
    CRUDLesson,CRUDSource,CRUDTeacher,CRUDPayment,CRUDStudentNote)
from tests.test_utils import load_test_data

class TestCRUD:
    def __init__(self, crud_class):
        if crud_class is None:
            raise ValueError("CRUD class is undefined")
        self.crud = crud_class

    def _session(self):
        return SessionLocal()

    def create(self, source: str, obj: str):
        data = load_test_data(source, obj)
        with self._session() as db:
            try:
                result = self.crud.create(db, data)
                db.commit()
                return result
            except:
                db.rollback()
                raise

    def create_bulk(self, source: str, obj: str):
        data = load_test_data(source, obj)
        with self._session() as db:
            try:
                result = self.crud.create_bulk(db, data)
                db.commit()
                return result
            except:
                db.rollback()
                raise

    def get_by_id(self, id: int):
        with self._session() as db:
            return self.crud.get(db, id)

    def delete_by_id(self, id: int):
        with self._session() as db:
            try:
                result = self.crud.delete(db, id)
                db.commit()
                return result
            except:
                db.rollback()
                raise

    def update_by_id(self, id: int, source: str, obj: str):
        data=load_test_data(source,obj)
        with self._session() as db:
            try:
                result = self.crud.update(db, id, data)
                db.commit()
                return result
            except:
                db.rollback()
                raise

def initial_import():
    def to_snake(name: str):
        return ''.join(['_'+c.lower() if c.isupper() else c for c in name]).lstrip('_')

    CRUDS=[CRUDStudent,CRUDTeacher,CRUDStudentCRM,CRUDSource,CRUDStudentNote,
           CRUDLesson,CRUDStudentBalance,CRUDPayment]
    for schema in CRUDS:
        
        name=to_snake(schema.model.__name__)+"_bulk"
        table=TestCRUD(schema)
        table.create_bulk('./data/init_import.json',name)
        #print(load_test_data('./data/init_import.json', name))
        #orm=TestCRUD(crud_class)
        #orm.create_bulk()


def test_student():
    print('#############TEST###############')
    
    student=TestCRUD(CRUDStudent)
    student.create('./data/students.json','student_create').report()
    #student.create_bulk('./data/init_import.json','student_bulk')
    #student.delete_by_id(1).report()
    #student.update_by_id(11,'./data/students.json','student_update')

def test_crm():
    print('#############TEST###############')
    student_crm=TestCRUD(CRUDStudentCRM)
    student_crm.create('./data/crm.json','standard').report()

def test_teacher():
    print('#############TEST###############')
    crud_class=CRUDTeacher()
    teacher=TestCRUD(crud_class)
    teacher.create('./data/teacher.json','standard').report()
    #teacher.delete_by_id(1).report()

def test_payments():
    print('#############TEST###############')
    crud_class=CRUDPayment()
    payment=TestCRUD(crud_class)
    payment.create('./data/payments.json','standard').report()

def main():
   initial_import()



       

if __name__=="__main__":
    main()