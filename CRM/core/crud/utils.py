from datetime import date
from sqlalchemy import Date
class Utils:
    @staticmethod
    def model_from_json(model, data: dict):
        columns = {c.name:c for c in model.__table__.columns}

        filtered ={}
        for key, value in data.items():
            if key not in columns:
                continue
            col = columns[key]
            if isinstance(col.type, Date):
                if isinstance(value,str):
                    try:
                        value=date.fromisoformat(value)
                    except Exception:
                        value=None
            filtered[key]=value
       
        return model(**filtered)
    