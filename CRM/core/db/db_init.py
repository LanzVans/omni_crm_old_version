from core.models.student import Student, StudentCRM, Source, StudentNote, StudentBalance, Payment, Lesson, Teacher
from core.db.database import Base,engine
from sqlalchemy import MetaData, text

class TestDB:
    @staticmethod
    def drop_atomic():
        with engine.connect() as conn:
            conn.execute(text("DROP SCHEMA public CASCADE"))
            conn.execute(text("CREATE SCHEMA public"))
            conn.commit()
    
    @staticmethod
    def drop_all():
        print("Dropping ALL tables...")
        Base.metadata.drop_all(bind=engine)
        print("Done.")
        
    @staticmethod
    def drop_tables(tables: list):
        print("Dropping selected tables...")
        meta=MetaData()
        meta.reflect(bind=engine)
        
        for table_name in tables:
            table = meta.tables.get(table_name)
            if table is not None:
                print(f"Dropping table: {table_name}")
                table.drop(engine)
        print("Done.")
                
    @staticmethod            
    def create_all():
        print("Creating ALL tables...")
        Base.metadata.create_all(bind=engine)
        print("Done.")   
        
    @staticmethod       
    def create_table_by_name(table_name: str):
        meta = MetaData()
        meta.reflect(bind=engine)

        table = meta.tables.get(table_name)
        if table is None:
            raise Exception(f"Table {table_name} not found in metadata")

        table.create(engine)
        
    @staticmethod
    def recreate_all():
        TestDB.drop_all()
        TestDB.create_all()        
        
def main():
    TestDB.drop_all()
    TestDB.create_all()
    pass
    
    
if __name__=="__main__":
    main()