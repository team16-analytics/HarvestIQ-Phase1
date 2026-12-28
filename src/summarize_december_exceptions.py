import csv
from collections import Counter
from pathlib import Path

source = Path("reports/december_amount_exceptions.csv")

with source.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("DECEMBER AMOUNT EXCEPTION SUMMARY")
print("=" * 40)
print(f"Total exceptions: {len(rows)}")

for field in ["transaction_class", "unit", "rate_basis", "original_type"]:
    print(f"\nBy {field.upper()}:")
    counts = Counter(row[field] for row in rows)
    for value, count in sorted(counts.items()):
        print(f"  {value}: {count}")

print("\nEXCEPTION SIZE")
ratios = []
for row in rows:
    expected = float(row["expected_amount"])
    recorded = float(row["recorded_amount"])
    ratios.append(recorded / expected if expected else 0)

print(f"Lowest recorded/expected ratio: {min(ratios):.3f}")
print(f"Highest recorded/expected ratio: {max(ratios):.3f}")

print("\nSummary complete. No source records modified.")
