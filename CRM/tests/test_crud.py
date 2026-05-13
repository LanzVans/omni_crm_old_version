from core.db.database import SessionLocal
from core.crud.crud import CRUDStudent
from core.db.db_init import TestDB 
from tests.test_utils import load_test_data


class Test_CRUD():
    CRUD_class=None
    
    def __init__(self):
        if self.CRUD_class is None:
            raise ValueError("Crud class is undef")
        
    def create(self,source:str,obj:str):
        obj = load_test_data(source,obj)
        db=SessionLocal()
        response=self.CRUD_class.create(db,obj)
        db.close()
        return response
    
    def create_bulk(self,source:str,obj:str):
        obj = load_test_data(source,obj)
        db=SessionLocal()
        response=self.CRUD_class.create_bulk(db,obj)
        db.close()
        return response
    
    def get_by_id(self,id:int):
        db=SessionLocal()
        response=self.CRUD_class.get(db,id)
        db.close()
        return response
    
    def delete_by_id(self,id:int):
        db=SessionLocal()
        response=self.CRUD_class.delete(db,id)
        db.close()
        return response

    def update_by_id(self,id:int):
        db=SessionLocal()
        response=self.CRUD_class.update(db,id)
        db.close()
        return response

      
def main():
    print('#############TEST###############')
    




       

if __name__=="__main__":
    main()