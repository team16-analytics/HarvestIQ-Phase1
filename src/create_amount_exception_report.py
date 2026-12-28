import csv
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")
output = Path("reports/december_amount_exceptions.csv")

kg_per_unit = {"Bag": 60, "Kg": 1, "Qtl": 100}
exceptions = []

with source.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

for row_number, row in enumerate(rows, start=2):
    qty = float(row["QTY"])
    rate = float(row["RATE"])
    amount = float(row["AMOUNT"])
    unit = row["UNIT"].strip()

    kg = qty * kg_per_unit[unit]

    if rate < 100:
        expected = kg * rate
        basis = "Per kg"
    else:
        expected = (kg / 100) * rate
        basis = "Per quintal"

    difference = amount - expected
    tolerance = max(1, expected * 0.01)

    if abs(difference) > tolerance:
        exceptions.append({
            "source_row": row_number,
            "transaction_class": row["TRANSACTION_CLASS"],
            "original_type": row["TYPE"],
            "unit": unit,
            "quantity": qty,
            "rate": rate,
            "rate_basis": basis,
            "recorded_amount": amount,
            "expected_amount": round(expected, 2),
            "difference": round(difference, 2),
            "market": row["MARKET"],
            "variety": row["VARIETY"],
            "grade": row["GRADE"],
        })

output.parent.mkdir(parents=True, exist_ok=True)

fields = list(exceptions[0].keys()) if exceptions else []

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(exceptions)

print("AMOUNT EXCEPTION REPORT")
print(f"Exceptions recorded: {len(exceptions)}")
print(f"Report: {output}")
print("No source records modified.")
print("Personal information and transaction references excluded.")
