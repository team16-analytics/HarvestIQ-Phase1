# HarvestIQ Phase 1
## December 2025 Data Reconciliation Summary

**Client:** Malwa Soya Processors Pvt. Ltd.
**Prepared by:** LogicVeda Technologies
**Reporting period:** December 2025
**Status:** Initial data review completed; exceptions pending verification.

---

## 1. Scope

This review covers the December 2025 purchase data slice extracted from the original twelve monthly files.

The original source files were preserved. December was processed using a separate working copy. No source records were modified.

## 2. Dataset overview

| Measure | Result |
|---|---:|
| Total records | 614 |
| Purchase records | 560 |
| Sale records | 54 |
| Records measured in Qtl | 440 |
| Records measured in Bag | 116 |
| Records measured in Kg | 58 |

Transaction classes were assigned while preserving the original transaction type.

## 3. Unit standardisation

The following conversions were applied:

- 1 Bag = 60 kg
- 1 Kg = 1 kg
- 1 Qtl = 100 kg

Standardised quantities were added to the working dataset. Original quantity and unit fields were retained.

## 4. Amount validation

Recorded amounts were compared with calculated amounts using the project rate convention:

- Rates below ₹100 are treated as per kg.
- Rates of ₹100 or above are treated as per quintal.
- A tolerance of 1% was applied, with a minimum tolerance of ₹1.

| Transaction class | Within 1% tolerance | Outside 1% tolerance | Total |
|---|---:|---:|---:|
| Purchase | 538 | 22 | 560 |
| Sale | 53 | 1 | 54 |
| **Total** | **591** | **23** | **614** |

The 23 outside-tolerance records are documented in `december_amount_exceptions.csv`.

These are exceptions requiring investigation, not confirmed accounting errors. No recorded amounts were changed.

## 5. Duplicate review

The duplicate review identified:

- Five extra rows across exact duplicate groups, proposed for setting aside after review.
- Six rows across three non-identical repeated-transaction-number groups, pending source verification.

The six non-identical records have matching recorded amounts within their respective groups but different quantities. The calculated amounts suggest that the larger quantities are more consistent with the recorded amounts. This is an arithmetic indication only, not confirmation of the correct source entries.

Both records in each non-identical group remain preserved pending verification against the original ledger or client confirmation.

See `december_duplicate_review.csv`.

## 6. Quality review

Moisture and foreign-matter fields were reviewed for the amount-exception records.

The project quality basis is:

- Moisture: 14%
- Foreign matter: 2%

Missing quality values were not imputed. The term "wet" was interpreted as 14% and flagged according to the current decision log.

No quality-based deductions or amount adjustments were applied. The available information does not establish a confirmed relationship between the quality observations and the amount exceptions.

See `december_exception_quality_review.csv`.

## 7. Payment-date and remarks review

Payment dates and remarks were reviewed for the 23 amount-exception records.

- 20 payment dates fall in December 2025.
- Three payments fall in January 2026.
- No invalid dates, missing dates or payment-before-transaction cases were identified among these 23 records.

The January payments are recorded as subsequent payments and are not automatically treated as errors.

Remarks included references to moisture, rain, kachra, dagi and blank entries. No unconfirmed deduction rules were inferred.

See `december_exception_payment_review.csv`.

## 8. Outstanding items

The following items require review or confirmation:

1. Verify the six non-identical repeated-number records against the original ledger or obtain client confirmation.
2. Confirm the proposed treatment of the five extra exact duplicate rows.
3. Obtain clarification for the 23 amount exceptions where required.
4. Confirm any applicable quality-related deduction or adjustment rules before applying them.
5. Complete the remaining project outputs, including the Daily Purchase Register, market-price comparison and dashboard.

## 9. Data protection and traceability

- Original monthly source files remain unchanged.
- Raw source data remains excluded from version control.
- Personal information and transaction references are excluded from the summary.
- Exceptions are documented separately for review.
- No unresolved transaction has been silently deleted or corrected.

## 10. Conclusion

The December 2025 working dataset contains 614 records, comprising 560 purchases and 54 sales.

Amount validation identified 23 outside-tolerance records. Duplicate review identified five extra exact-duplicate rows proposed for review and six non-identical repeated-number records awaiting source verification.

The December data review is documented, but unresolved exceptions remain open. This summary does not constitute final approval of the source transactions or completion of all Phase 1 deliverables.

Further processing of the remaining monthly files should wait for client confirmation of the December data slice.
