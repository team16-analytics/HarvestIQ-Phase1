import csv
from collections import Counter
from pathlib import Path

source = Path("data/raw/december_2025_working.csv")
output = Path("data/processed/december_2025_classified.csv")

classification = {
    "PUR": "Purchase",
    "Purchase": "Purchase",
    "Kharidi": "Purchase",
    "Sale": "Sale",
    "Oil Sale": "Sale",
    "Meal Sale": "Sale",
}

with source.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = reader.fieldnames + ["TRANSACTION_CLASS"]

unmapped = sorted({
    row["TYPE"].strip()
    for row in rows
    if row["TYPE"].strip() not in classification
})

if unmapped:
    raise ValueError(f"Unmapped transaction types: {unmapped}")

for row in rows:
    row["TRANSACTION_CLASS"] = classification[row["TYPE"].strip()]

output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

counts = Counter(row["TRANSACTION_CLASS"] for row in rows)

print("DECEMBER 2025 TRANSACTION CLASSIFICATION")
print(f"Records classified: {len(rows)}")
for category, count in sorted(counts.items()):
    print(f"{category}: {count}")
print(f"Output created: {output}")
print("Original TYPE values preserved.")
