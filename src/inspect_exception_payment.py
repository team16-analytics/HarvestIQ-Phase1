import csv
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")
exceptions = Path("reports/december_amount_exceptions.csv")
output = Path("reports/december_exception_payment_review.csv")

with source.open("r", encoding="utf-8-sig", newline="") as f:
    source_rows = list(csv.DictReader(f))

with exceptions.open("r", encoding="utf-8-sig", newline="") as f:
    exception_rows = list(csv.DictReader(f))

fields = [
    "source_row",
    "original_type",
    "market",
    "recorded_amount",
    "expected_amount",
    "pay_date",
    "remarks"
]

review = []

for item in exception_rows:
    index = int(item["source_row"]) - 2
    original = source_rows[index]

    review.append({
        "source_row": item["source_row"],
        "original_type": item["original_type"],
        "market": item["market"],
        "recorded_amount": item["recorded_amount"],
        "expected_amount": item["expected_amount"],
        "pay_date": original["PAY_DATE"],
        "remarks": original["REMARKS"],
    })

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(review)

print(f"Payment review created: {output}")
print(f"Records reviewed: {len(review)}")
print("No source records modified.")
