import csv
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")
exceptions = Path("reports/december_amount_exceptions.csv")
output = Path("reports/december_exception_quality_review.csv")

with source.open("r", encoding="utf-8-sig", newline="") as f:
    source_rows = list(csv.DictReader(f))

with exceptions.open("r", encoding="utf-8-sig", newline="") as f:
    exception_rows = list(csv.DictReader(f))

fields = [
    "source_row", "original_type", "unit", "quantity", "rate",
    "recorded_amount", "expected_amount", "difference",
    "moisture", "foreign_matter"
]

review = []

for item in exception_rows:
    index = int(item["source_row"]) - 2
    original = source_rows[index]

    review.append({
        "source_row": item["source_row"],
        "original_type": item["original_type"],
        "unit": item["unit"],
        "quantity": item["quantity"],
        "rate": item["rate"],
        "recorded_amount": item["recorded_amount"],
        "expected_amount": item["expected_amount"],
        "difference": item["difference"],
        "moisture": original["MOISTURE"],
        "foreign_matter": original["FOREIGN_MATTER"],
    })

with output.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(review)

print(f"Quality review created: {output}")
print(f"Exceptions reviewed: {len(review)}")
print("Personal information and transaction references excluded.")
print("No source records modified.")
