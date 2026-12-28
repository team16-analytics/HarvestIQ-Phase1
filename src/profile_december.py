import csv
from collections import Counter
from pathlib import Path

FILE = Path("data/raw/december_2025_working.csv")

PERSONAL_FIELDS = {"PARTY_CODE", "PARTY_NAME", "MOBILE", "VILLAGE"}
SAFE_FIELDS = ["TYPE", "UNIT", "MARKET", "VARIETY", "GRADE"]

with FILE.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    columns = reader.fieldnames or []

print("\nDECEMBER 2025 DATA QUALITY AUDIT")
print("=" * 40)
print(f"Total records: {len(rows)}")
print(f"Total columns: {len(columns)}")
print(f"Personal-information columns excluded from output: {len(PERSONAL_FIELDS.intersection(columns))}")

print("\nBLANK VALUES")
for column in columns:
    if column in PERSONAL_FIELDS:
        continue
    blanks = sum(not row.get(column, "").strip() for row in rows)
    print(f"{column}: {blanks}")

print("\nCATEGORY COUNTS")
for column in SAFE_FIELDS:
    if column in columns:
        counts = Counter(row.get(column, "").strip() or "[BLANK]" for row in rows)
        print(f"\n{column}:")
        for value, count in sorted(counts.items()):
            print(f"  {value}: {count}")

print("\nDUPLICATE CHECKS")
exact_duplicates = len(rows) - len({
    tuple(row.get(col, "") for col in columns) for row in rows
})
transaction_counts = Counter(row.get("TXN_NO", "").strip() for row in rows)
repeated_numbers = sum(1 for count in transaction_counts.values() if count > 1)

print(f"Extra exact duplicate rows: {exact_duplicates}")
print(f"Transaction numbers appearing more than once: {repeated_numbers}")

print("\nAudit complete. No personal information or transaction IDs displayed.")
