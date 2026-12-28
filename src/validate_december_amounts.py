
import csv
from collections import Counter, defaultdict
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")

KG_PER_UNIT = {"Bag": 60, "Kg": 1, "Qtl": 100}
results = defaultdict(Counter)
examples = []

with source.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    transaction_class = row["TRANSACTION_CLASS"]
    qty = float(row["QTY"])
    rate = float(row["RATE"])
    amount = float(row["AMOUNT"])
    unit = row["UNIT"].strip()

    if unit not in KG_PER_UNIT:
        results[transaction_class]["Unknown unit"] += 1
        continue

    kg = qty * KG_PER_UNIT[unit]

    if rate < 100:
        expected = kg * rate
        basis = "per kg"
    else:
        expected = (kg / 100) * rate
        basis = "per quintal"

    difference = amount - expected

    if abs(difference) <= max(1, expected * 0.01):
        results[transaction_class]["Within 1% tolerance"] += 1
    else:
        results[transaction_class]["Outside 1% tolerance"] += 1

        if len(examples) < 15:
            examples.append({
                "class": transaction_class,
                "unit": unit,
                "qty": qty,
                "rate": rate,
                "rate_basis": basis,
                "recorded_amount": amount,
                "expected_amount": round(expected, 2),
                "difference": round(difference, 2)
            })

print("DECEMBER 2025 AMOUNT VALIDATION")
print("=" * 45)

for transaction_class in sorted(results):
    print(f"\n{transaction_class.upper()}")
    for category, count in results[transaction_class].items():
        print(f"  {category}: {count}")

print("\nFIRST 15 MISMATCH EXAMPLES")
for item in examples:
    print(item)

print("\nValidation complete. No records modified.")
print("Personal information and transaction references excluded.")
