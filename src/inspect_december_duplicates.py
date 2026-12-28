import csv
import hashlib
from collections import defaultdict
from pathlib import Path

FILE = Path("data/raw/december_2025_working.csv")
PERSONAL = {"PARTY_CODE", "PARTY_NAME", "MOBILE", "VILLAGE"}

with FILE.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    columns = reader.fieldnames
    rows = list(reader)

groups = defaultdict(list)

for row_number, row in enumerate(rows, start=2):
    txn = row["TXN_NO"].strip()
    groups[txn].append((row_number, row))

print("DECEMBER 2025 — DUPLICATE INVESTIGATION")
print("=" * 45)

for txn, entries in groups.items():
    if len(entries) < 2:
        continue

    digest = hashlib.sha256(txn.encode()).hexdigest()[:10]
    print(f"\nTransaction reference: {digest}")
    print(f"CSV row numbers: {[number for number, _ in entries]}")

    first = entries[0][1]
    identical = all(
        all(row.get(col, "") == first.get(col, "") for col in columns)
        for _, row in entries[1:]
    )

    print("Classification:", "EXACT DUPLICATE" if identical else "NON-IDENTICAL REPEATED NUMBER")

    if not identical:
        for col in columns:
            if col in PERSONAL or col == "TXN_NO":
                continue

            values = {row.get(col, "") for _, row in entries}
            if len(values) > 1:
                print(f"  {col}: {sorted(values)}")

print("\nInvestigation complete. Personal information and raw transaction numbers were not displayed.")
