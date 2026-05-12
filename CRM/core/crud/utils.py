class Utils:
    @staticmethod
    def model_from_json(model, data: dict):
        columns = {c.name for c in model.__table__.columns}
        filtered = {k: v for k,v in data.items() if k in columns}
        return model(**filtered)
    