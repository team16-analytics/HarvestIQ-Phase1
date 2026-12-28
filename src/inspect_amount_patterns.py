import csv
from collections import defaultdict
from pathlib import Path

path = Path("reports/december_amount_exceptions.csv")

with path.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

groups = defaultdict(list)

for row in rows:
    key = (row["original_type"], row["unit"], row["rate_basis"])
    groups[key].append(row)

print("DECEMBER AMOUNT EXCEPTIONS — GROUPED PATTERNS")
print("=" * 55)

for (txn_type, unit, basis), items in sorted(groups.items()):
    ratios = [
        float(r["recorded_amount"]) / float(r["expected_amount"])
        for r in items if float(r["expected_amount"]) != 0
    ]

    print(
        f"{txn_type} | {unit} | {basis}: "
        f"{len(items)} exceptions; "
        f"recorded/expected range: "
        f"{min(ratios):.3f}–{max(ratios):.3f}"
    )

print("\nNo source records modified.")
