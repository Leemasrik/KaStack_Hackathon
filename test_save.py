import json

from db_operations import save_all

with open("sample.json","r") as f:
    payload = json.load(f)

save_all(payload)

print("Inserted Successfully")