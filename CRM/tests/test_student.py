from core.db.database import SessionLocal
from core.crud.students import CRUDStudent
from pathlib import Path
from core.db.db_init import TestDB 
import json
from pathlib import Path

def load_test_data(filename: str):
    path = Path(__file__).parent /filename
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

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
    recreate_import()
    #delete_by_id(1)
    update_by_id(2)
    

if __name__=="__main__":
    main()