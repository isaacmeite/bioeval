import csv
import json 

def load_json(path):
     with open(path, "r", encoding="utf-8") as f:
          return json.load(f)

def extract_records(records):
     record_list = []
     for pmid, record in records.items():
          record_list.append({"id": pmid, **record})
     return record_list

def save_dataset(records, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f)
        