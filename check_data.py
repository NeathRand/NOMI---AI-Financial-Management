import json

from src.schema import validate_output

rows = []
for line in open("data/wild_test.jsonl"):
    if line.strip():
        rows.append(json.loads(line))

print("rows:", len(rows))

for number, row in enumerate(rows, start=1):
    problems = validate_output(row["output"])
    print(number, problems)