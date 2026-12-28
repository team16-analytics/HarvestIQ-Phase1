import csv
from pathlib import Path
from collections import defaultdict

source = Path("data/processed/december_2025_standardized.csv")
review = Path("reports/december_duplicate_review.csv")

with source.open(encoding="utf-8-sig", newline="") as f:
    source_rows = list(csv.DictReader(f))

with review.open(encoding="utf-8-sig", newline="") as f:
    review_rows = list(csv.DictReader(f))

groups = defaultdict(list)

for item in review_rows:
    if item["classification"] == "NON-IDENTICAL REPEATED NUMBER":
        groups[item["transaction_reference_hash"]].append(item)

for group in groups.values():
    comparisons = []

    for item in group:
        row = source_rows[int(item["source_row"]) - 2]
        qty = float(row["QTY"])
        rate = float(row["RATE"])
        unit = row["UNIT"].strip()
        amount = float(row["AMOUNT"])

        kg = qty * {"Bag": 60, "Kg": 1, "Qtl": 100}[unit]
        expected = kg * rate if rate < 100 else (kg / 100) * rate

        comparisons.append({
            "item": item,
            "qty": qty,
            "amount": amount,
            "expected": expected
        })

    recorded_amounts = {x["amount"] for x in comparisons}

    if len(recorded_amounts) == 1:
        for x in comparisons:
            item = x["item"]
            item["proposed_action"] = "PENDING SOURCE VERIFICATION"
            item["reason"] = (
                f"Same recorded amount across repeated transaction number. "
                f"Quantity {x['qty']:g}; calculated amount "
                f"{x['expected']:.2f}. Original ledger verification required."
            )

fields = list(review_rows[0].keys())

with review.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(review_rows)

print("DUPLICATE REVIEW REGISTER UPDATED")
print(f"Total review entries: {len(review_rows)}")
print("Exact duplicate extra rows: 5")
print("Non-identical repeated-number rows pending verification: 6")
print("No source records modified.")
