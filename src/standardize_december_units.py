import csv
from pathlib import Path

source = Path("data/processed/december_2025_classified.csv")
output = Path("data/processed/december_2025_standardized.csv")

KG_PER_UNIT = {
    "Bag": 60,
    "Kg": 1,
    "Qtl": 100,
}

with source.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = reader.fieldnames + ["STANDARD_QTY_KG", "STANDARD_QTY_QTL"]

for row in rows:
    quantity = float(row["QTY"])
    factor = KG_PER_UNIT[row["UNIT"].strip()]

    kg = quantity * factor

    row["STANDARD_QTY_KG"] = round(kg, 2)
    row["STANDARD_QTY_QTL"] = round(kg / 100, 2)

output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("DECEMBER 2025 UNIT STANDARDISATION")
print(f"Records processed: {len(rows)}")
print(f"Output: {output}")
print("Original QTY and UNIT columns preserved.")
