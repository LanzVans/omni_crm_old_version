from core.db.database import SessionLocal
from core.db.db_init import TestDB
from core.crud.student_crm import CRUDStudent_crm
from tests.test_utils import load_test_data

def create_by_id():
    crm=load_test_data(filename='./data/crm.json',key='student_standard')
    db=SessionLocal()
    CRUDStudent_crm.create_crm(db=db, data=crm)
    db.close()

def delete_by_id(id):
    db=SessionLocal()
    CRUDStudent_crm.delete_crm(db=db, id=id)
    db.close()

def get_by_id(id):
    db=SessionLocal()
    CRUDStudent_crm.get_crm(db=db,id=id).report()
    db.close()

def update_by_id(id):
    crm=load_test_data(filename='./data/crm.json',key='student_update')
    db=SessionLocal()
    CRUDStudent_crm.update_crm(db=db,id=id,crm_in=crm)#.report()

def main():
    #delete_by_id(1)
    #create_by_id()
    update_by_id(333)

if __name__=='__main__':
    main()