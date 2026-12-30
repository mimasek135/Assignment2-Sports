import json
from task3 import read_records

records = read_records()
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4, ensure_ascii=False)

with open("records.json", "r", encoding="utf-8") as file:
    restored = json.load(file)

for match in restored:
    print(match)

print("Restored appearances:", len(restored))
print("Total points:", sum(match["value"] for match in restored))
