import csv
from collections import defaultdict
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")

groups = defaultdict(list)

with source.open("r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        key = (row["TRANSACTION_CLASS"], row["UNIT"])
        groups[key].append(row)

print("DECEMBER 2025 RATE AND AMOUNT REVIEW")
print("=" * 45)

for (transaction, unit), rows in sorted(groups.items()):
    rates = [float(r["RATE"]) for r in rows]
    amounts = [float(r["AMOUNT"]) for r in rows]

    below_100 = sum(rate < 100 for rate in rates)
    at_or_above_100 = sum(rate >= 100 for rate in rates)

    print(f"\n{transaction} | {unit}")
    print(f"Records: {len(rows)}")
    print(f"Rates below 100: {below_100}")
    print(f"Rates at or above 100: {at_or_above_100}")
    print(f"Minimum rate: {min(rates):,.2f}")
    print(f"Maximum rate: {max(rates):,.2f}")
    print(f"Minimum amount: {min(amounts):,.2f}")
    print(f"Maximum amount: {max(amounts):,.2f}")

print("\nRate and amount review complete.")
print("No source values modified.")
