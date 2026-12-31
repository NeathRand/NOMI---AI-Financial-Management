import json

from src.schema import validate_output

FILES = [
    "data/train.jsonl",
    "data/valid.jsonl",
    "data/test.jsonl",
    "data/wild_test.jsonl",
]


def load_rows(path):
    rows = []
    for line in open(path):
        if line.strip():
            rows.append(json.loads(line))
    return rows


all_rows = {}

for path in FILES:
    rows = load_rows(path)
    all_rows[path] = rows

    bad = 0
    for number, row in enumerate(rows, start=1):
        problems = validate_output(row["output"])
        if problems:
            bad += 1
            print(path, "row", number, problems)

    print(path, len(rows), "rows,", bad, "bad")


train_inputs = {row["input"] for row in all_rows["data/train.jsonl"]}
valid_inputs = {row["input"] for row in all_rows["data/valid.jsonl"]}
test_inputs = {row["input"] for row in all_rows["data/test.jsonl"]}
wild_inputs = {row["input"] for row in all_rows["data/wild_test.jsonl"]}

print("train/valid overlap:", len(train_inputs & valid_inputs))
print("train/test overlap:", len(train_inputs & test_inputs))
print("valid/test overlap:", len(valid_inputs & test_inputs))
print("train/wild overlap:", len(train_inputs & wild_inputs))

wild_merchants = {
    row["output"]["merchant"]
    for row in all_rows["data/wild_test.jsonl"]
    if row["output"]["merchant"]
}

leaked = [
    merchant
    for merchant in wild_merchants
    if any(
        merchant.lower() in row["input"].lower()
        for row in all_rows["data/train.jsonl"]
    )
]

print("wild merchants in train:", leaked)