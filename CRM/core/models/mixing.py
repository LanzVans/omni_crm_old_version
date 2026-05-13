import json
from datetime import datetime, date
from sqlalchemy import Column, DateTime,func

class AlchemyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return super().default(obj)

class TimestampMixin:
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(), onupdate=func.now())

class ORMReport:
     def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
     def report(self):
         object_json = json.dumps(
             ORMReport.to_dict(self),
             ensure_ascii=False,
             indent=4,
             cls=AlchemyEncoder
         )
         print(object_json)