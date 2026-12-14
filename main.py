from src.ingestion import load_json, extract_records, save_dataset
from src.validation import validate_record, remove_duplicates

data = load_json("data/ori_pqaa.json")
records = extract_records(data)

print(type(records))
print(records[0].keys())
print(records[0]["id"])

