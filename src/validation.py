REQUIRED_KEYS = {"id","QUESTION", "CONTEXTS", "LABELS", "LONG_ANSWER", "MESHES", "final_decision"}

RECORD_SCHEMA = {
    "id": str,
    "QUESTION": str,
    "CONTEXTS": list,
    "LABELS": list,
    "LONG_ANSWER": str,
    "MESHES": list,
    "final_decision": str
}

def validate_record(record):

    if not isinstance(record, dict):
          raise TypeError("Record is not a dictionary")

    if not record:
        raise ValueError("Record is empty.")

    for key, expected_type in RECORD_SCHEMA.items():
        if key not in record:
              raise KeyError(f"Missing key '{key} in record.")
        if not isinstance(record[key], expected_type):
            raise TypeError(f"Record key '{key}' must be of type {expected_type.__name__}.")
        
    return True


def remove_duplicates(records):

    for record in records:
          if records.count(record) > 1:
               records.remove(record)
    return records 
