from core.db.database import SessionLocal
from core.crud.student import CRUDStudent
from pathlib import Path
from core.db.db_init import TestDB 

from tests.test_utils import load_test_data


def recreate_import():
    TestDB.recreate_all()
    students=load_test_data('students.json')
    db=SessionLocal()
    print(CRUDStudent.create_bulk(db,students))
    db.close()
    
def get_by_id(id: int):
    db=SessionLocal()
    CRUDStudent.get(db=db,id=id)
    db.close()
    
def get_all():
    db=SessionLocal()
    students = CRUDStudent.get_all(db)
    [s.report() for s in students]
    db.close()
 
def delete_by_id(id: int):
    db=SessionLocal()
    CRUDStudent.delete(db,id)
    db.close() 
    
def update_by_id(id:int):
     db=SessionLocal() 
     student_in={"first_name":"Nike"}
     CRUDStudent.update(db,id,student_in).report()    
     db.close()
      
def main():
    get_all()
    #update_by_id(2)
    

if __name__=="__main__":
    main()