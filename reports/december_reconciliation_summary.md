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

### Purchase channel breakdown

| Purchase channel | Records | Quantity (Qtl) | Recorded amount (₹) |
|---|---:|---:|---:|
| Indore mandi | 150 | 5,233.2 | 21,006,620 |
| Dewas mandi | 131 | 4,449.6 | 19,363,835 |
| Plant gate | 136 | 4,071.0 | 16,523,892 |
| Market not stated | 143 | 5,139.0 | 21,999,422 |
| **Total** | **560** | **18,892.8** | **78,893,769** |

The 143 records with no stated market are kept as a separate category. They are not assigned to plant gate or mandi purchases.

Transaction classes were assigned while preserving the original transaction type.

## 3. Purchase-cost comparison basis

The client confirmed the following cost components for the first-slice gate-versus-mandi comparison:

- Mandi fee: 1.5% for mandi purchases.
- Indore transport: ₹40 per quintal.
- Dewas transport: ₹60 per quintal.
- Agent commission: ₹15 per quintal, only where an agent is involved.
- Plant-gate purchases: no mandi fee, mandi transport or mandi agent commission.

The 143 purchases with no stated market remain separate and are excluded from the gate-versus-mandi comparison until their purchase channel is clarified.

These rules are used for the December 2025 first-slice comparison only. No other monthly files are to be processed before client confirmation.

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

The client-confirmed quality benchmarks are:

- Moisture: 14%.
- Foreign matter: 2%.

These benchmarks are assessed independently. The 2% foreign-matter benchmark does not change, replace or override the 14% moisture rule.

Rows described as "wet" are interpreted as 14% moisture and flagged.

Missing measurements remain missing and are flagged:
- 120 records have missing moisture values.
- 137 records have missing foreign-matter values.

Missing values are documented as a working assumption, not a client-confirmed decision. No missing values are imputed.

Records are excluded only from calculations requiring the missing measurement. No unconfirmed combined quality deduction method is applied.

Dagi is classified as Below FAQ. Black soybean remains separately identified and is not combined with yellow soybean for price or MSP comparisons.

No quality-based amount adjustments have been applied to the 23 amount exceptions.

See `docs/decision_log.md` for the documented rules and assumptions.

## 7. Payment-date and remarks review

Payment dates and remarks were reviewed for the 23 amount-exception records.

- 20 payment dates fall in December 2025.
- Three payments fall in January 2026.
- No invalid dates, missing dates or payment-before-transaction cases were identified among these 23 records.

The January payments are recorded as subsequent payments and are not automatically treated as errors.

Remarks included references to moisture, rain, kachra, dagi and blank entries. No unconfirmed deduction rules were inferred.

See `december_exception_payment_review.csv`.

## 8. Outstanding items

The following items remain open:

1. Verify the six non-identical repeated-number records against the original ledger or obtain client confirmation.
2. Confirm the proposed treatment of the five extra exact-duplicate rows.
3. Review the 23 amount exceptions using the completed exception register. Their causes remain unconfirmed where supporting evidence is unavailable.
4. Confirm any quality-related deduction or adjustment formula before applying it. The 14% moisture and 2% foreign-matter benchmarks remain separate.
5. Complete the remaining first-slice outputs, including the Daily Purchase Register, market-price comparison and dashboard.

Further monthly files must not be processed until the client confirms the December 2025 data slice.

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
