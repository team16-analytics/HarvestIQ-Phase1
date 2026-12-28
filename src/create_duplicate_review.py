import csv
import hashlib
from collections import defaultdict
from pathlib import Path

source = Path("data/raw/december_2025_working.csv")
output = Path("reports/december_duplicate_review.csv")

with source.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    columns = reader.fieldnames
    rows = list(reader)

groups = defaultdict(list)

for row_number, row in enumerate(rows, start=2):
    groups[row["TXN_NO"].strip()].append((row_number, row))

output.parent.mkdir(parents=True, exist_ok=True)

review = []

for txn, entries in groups.items():
    if len(entries) < 2:
        continue

    first = entries[0][1]

    identical = all(
        all(row.get(col, "") == first.get(col, "") for col in columns)
        for _, row in entries[1:]
    )

    reference = hashlib.sha256(txn.encode()).hexdigest()[:10]

    for index, (row_number, row) in enumerate(entries):
        if identical:
            action = "RETAIN" if index == 0 else "SET ASIDE"
            classification = "EXACT DUPLICATE"
            reason = (
                "First occurrence retained"
                if index == 0
                else "Extra exact duplicate row"
            )
        else:
            action = "PENDING REVIEW"
            classification = "NON-IDENTICAL REPEATED NUMBER"
            reason = "Quantity differs; both rows retained pending review"

        review.append({
            "source_row": row_number,
            "transaction_reference_hash": reference,
            "classification": classification,
            "proposed_action": action,
            "reason": reason
        })

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=review[0].keys())
    writer.writeheader()
    writer.writerows(review)

print(f"Review report created: {output}")
print(f"Rows documented: {len(review)}")
print(f"Exact duplicate extra rows: {sum(r['proposed_action'] == 'SET ASIDE' for r in review)}")
print(f"Rows pending review: {sum(r['proposed_action'] == 'PENDING REVIEW' for r in review)}")
