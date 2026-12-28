import csv
from pathlib import Path

path = Path("reports/december_amount_exceptions.csv")

with path.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("DECEMBER 2025 — INDIVIDUAL AMOUNT EXCEPTIONS")
print("=" * 90)

for row in rows:
    expected = float(row["expected_amount"])
    recorded = float(row["recorded_amount"])
    ratio = recorded / expected if expected else 0

    print(
        f"Row {row['source_row']} | "
        f"{row['original_type']} | "
        f"{row['unit']} | "
        f"Qty: {row['quantity']} | "
        f"Rate: {row['rate']} ({row['rate_basis']}) | "
        f"Recorded: {recorded:.2f} | "
        f"Expected: {expected:.2f} | "
        f"Ratio: {ratio:.3f}"
    )

print("\nNo source records modified.")
