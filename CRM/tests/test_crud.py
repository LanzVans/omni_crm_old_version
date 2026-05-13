from core.db.database import SessionLocal
from core.crud.crud import CRUDStudent
from core.db.db_init import TestDB 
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

def test_student():
    print('#############TEST###############')
    crud_class=CRUDStudent()
    student=TestCRUD(crud_class)
    student.create('./data/students.json','student_create')
    #student.delete_by_id(1).report()
    #student.update_by_id(11,'./data/students.json','student_update')


      
def main():
   test_student()



       

if __name__=="__main__":
    main()