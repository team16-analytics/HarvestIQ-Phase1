import csv
from collections import Counter, defaultdict
from pathlib import Path

source = Path("data/processed/december_2025_classified.csv")

groups = defaultdict(list)

with source.open("r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        key = (row["TRANSACTION_CLASS"], row["UNIT"])
        groups[key].append(row)

print("DECEMBER 2025 QUANTITY AND UNIT REVIEW")
print("=" * 45)

for (transaction, unit), rows in sorted(groups.items()):
    quantities = [float(row["QTY"]) for row in rows]
    print(f"{transaction} | {unit}")
    print(f"  Records: {len(rows)}")
    print(f"  Total quantity in original unit: {sum(quantities):,.2f}")
    print(f"  Minimum quantity: {min(quantities):,.2f}")
    print(f"  Maximum quantity: {max(quantities):,.2f}")

print("\nUnit review complete. Original quantities unchanged.")
