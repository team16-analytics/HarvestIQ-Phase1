import csv
from pathlib import Path
from collections import defaultdict

source = Path("data/processed/december_2025_standardized.csv")
review = Path("reports/december_duplicate_review.csv")

with source.open(encoding="utf-8-sig", newline="") as f:
    records = list(csv.DictReader(f))

with review.open(encoding="utf-8-sig", newline="") as f:
    duplicate_rows = list(csv.DictReader(f))

groups = defaultdict(list)

for item in duplicate_rows:
    if item["classification"] == "NON-IDENTICAL REPEATED NUMBER":
        groups[item["transaction_reference_hash"]].append(item)

fields = [
    "TXN_DATE", "TYPE", "VARIETY", "GRADE",
    "QTY", "UNIT", "RATE", "AMOUNT", "MARKET",
    "MOISTURE", "FOREIGN_MATTER", "PAY_DATE"
]

print("REPEATED TRANSACTION INVESTIGATION")
print("=" * 65)

for reference, items in groups.items():
    print(f"\nGROUP: {reference}")

    for item in items:
        row = records[int(item["source_row"]) - 2]
        print(f"\nSource row: {item['source_row']}")

        for field in fields:
            value = row.get(field, "").strip()
            print(f"  {field}: {value or 'MISSING'}")

print("\nNo source records modified.")
print("Personal information and transaction numbers excluded.")
