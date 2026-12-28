import csv
from datetime import datetime
from pathlib import Path

source = Path("data/processed/december_2025_standardized.csv")
exceptions = Path("reports/december_amount_exceptions.csv")

formats = [
    "%d-%m-%Y", "%d-%b-%y", "%d/%m/%y",
    "%Y-%m-%d", "%d-%b-%Y", "%d/%m/%Y"
]

def parse_date(value):
    value = value.strip()
    if not value:
        return None
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None

with source.open(encoding="utf-8-sig", newline="") as f:
    source_rows = list(csv.DictReader(f))

with exceptions.open(encoding="utf-8-sig", newline="") as f:
    exception_rows = list(csv.DictReader(f))

print("DECEMBER EXCEPTION DATE VALIDATION")
print("=" * 75)

for item in exception_rows:
    row = source_rows[int(item["source_row"]) - 2]

    txn = parse_date(row["TXN_DATE"])
    pay = parse_date(row["PAY_DATE"])

    if not txn:
        status = "INVALID OR MISSING TRANSACTION DATE"
    elif not pay:
        status = "INVALID OR MISSING PAYMENT DATE"
    elif pay < txn:
        status = "PAYMENT BEFORE TRANSACTION"
    elif pay.year != 2025 or pay.month != 12:
        status = "PAYMENT OUTSIDE DECEMBER"
    else:
        status = "DATES VALID"

    print(
        f"Row {item['source_row']} | "
        f"Transaction: {row['TXN_DATE']} | "
        f"Payment: {row['PAY_DATE'] or 'MISSING'} | {status}"
    )

print("\nNo source records modified.")
