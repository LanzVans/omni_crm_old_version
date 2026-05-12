import json
from pathlib import Path

def load_test_data(filename: str, key:str|None=None):
    path = Path(__file__).parent /filename
    with open(path, "r", encoding="utf-8") as f:
        data=json.load(f)
    
    if key is None:
        return data
    if key not in data:
        raise KeyError(f"Key is not found in '{filename}'")
    
    return data[key]
    