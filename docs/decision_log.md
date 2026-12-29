# HARVESTIQ – PROJECT DECISION LOG

**Version:** 0.4 – Updated Following Client Approval  
**Client:** Malwa Soya Processors Pvt. Ltd.  
**Project:** Soybean Procurement Analytics – HarvestIQ Phase 1  
**Prepared by:** LogicVeda Technologies  
**Project Contact:** Stanley – Team Point of Contact  
**Last Updated:** 28 December 2026

This document records confirmed client instructions, project team decisions, proposed assumptions and outstanding implementation considerations for the HarvestIQ Phase 1 project.

Each decision is documented to maintain consistency between the technical design document, data processing workflow, calculations and final project deliverables.

---

## Decision 001: Agent Commission Applicability

**Date:** 28 December 2026  
**Category:** Client-confirmed business rule  
**Status:** Confirmed

**Decision:**

Agent commission will be applied at Rs 15 per quintal only to mandi purchases where an agent is involved in the transaction.

- Mandi purchases involving an agent will include Rs 15 per quintal agent commission.
- Mandi purchases without an agent will not include agent commission.
- Plant-gate purchases will not include agent commission.

**Reason:**

The client confirmed that agent commission is applicable only where an agent is involved in a mandi transaction.

**Implementation:**

The landed-cost calculation will check the purchase type and agent involvement before applying the commission.

---

## Decision 002: Treatment of Missing Moisture and Foreign Matter Values

**Date:** 28 December 2026  
**Category:** Working assumption  
**Status:** Pending client confirmation

**Working assumption:**

Records with missing moisture or foreign matter (FM) measurements will not be assigned estimated or assumed values.

- Original missing values will be retained as missing.
- Affected records will be flagged in the data quality log.
- Records will be excluded only from calculations that require the missing measurement.
- Such records may still be included in other analyses where the missing measurement is not required.
- No missing value will be imputed without an approved rule.

**Reason:**

To avoid introducing unsupported quality measurements into the dataset and calculations.

**Implementation:**

Missing moisture and FM values will be identified during validation and documented. Their treatment will be consistent across the analytical datasets and reports.

This remains a working assumption pending client confirmation and is not an approved client decision.

---

## Decision 003: Combined Moisture and Foreign Matter Deduction Method

**Date:** 28 December 2026  
**Category:** Project team decision  
**Status:** Documented

**Decision:**

Moisture and foreign matter deductions will be calculated separately, added together and applied once to the recorded net weight.

The standard quality benchmarks are:

- Moisture: 14%.
- Foreign matter (FM): 2%.

Each complete percentage point above the applicable benchmark attracts a 1% weight deduction.

**Calculation example:**

For a record with:

- Moisture: 16%.
- Foreign matter: 4%.
- Recorded net weight: 1,000 kg.

The deductions will be calculated as follows:

- Moisture deduction: 16% − 14% = 2%.
- FM deduction: 4% − 2% = 2%.
- Combined deduction: 2% + 2% = 4%.
- Total weight deduction: 1,000 kg × 4% = 40 kg.
- Adjusted net weight: 1,000 kg − 40 kg = 960 kg.

**Reason:**

This approach provides a consistent method for calculating the combined effect of moisture and foreign matter deductions.

**Implementation:**

The calculation will be implemented centrally and applied consistently across relevant processing, reporting and dashboard calculations. The combined deduction method remains a team working assumption and is not a separately confirmed client formula.

---

## Decision 004: Proposed Analytical Data Model

**Date:** 28 December 2026  
**Category:** Proposed team assumption  
**Status:** Pending implementation review

**Decision:**

The team proposes the following analytical data model:

1. **Purchases:** Individual soybean purchase transactions, including purchase date, quantity, rate, quality measurements, buy point, market and agent codes where applicable.
2. **Farmers:** Farmer reference records identified using farmer codes.
3. **Agents:** Agent reference records identified using agent codes.
4. **Buy Points:** Reference records identifying plant-gate and mandi purchase locations.
5. **Calendar:** Date reference table supporting daily, weekly and monthly analysis.
6. **Daily Public Prices:** Daily soybean market prices and arrivals for Indore and Dewas, including minimum, maximum and modal prices.
7. **Data Quality Log:** Records of validation issues, corrections, excluded records and reasons for exclusion.

**Reason:**

A structured analytical model will support consistent data processing, reporting and dashboard development while maintaining traceability.

**Implementation:**

The proposed tables will be connected using appropriate identifiers, including purchase dates, farmer codes, agent codes, buy-point codes and market information.

The final structure may be adjusted following further understanding of the supplied data.

---

## Decision 005: Proposed Dashboard Structure

**Date:** 28 December 2026  
**Category:** Proposed team assumption  
**Status:** Pending implementation review

**Decision:**

The team proposes a Streamlit-based interactive management dashboard with the following sections:

1. **Procurement Overview:** Total purchase quantity, total purchase value, average purchase rate and purchase trends.
2. **Gate vs Mandi Cost Comparison:** Comparison of plant-gate purchase costs against mandi landed costs, including applicable mandi fees, transport and agent commission.
3. **MSP Analysis:** Comparison of eligible yellow soybean purchase prices against the official Minimum Support Price, including the weekly share of purchases below MSP.
4. **Quality and Deduction Analysis:** Analysis of moisture, foreign matter, quality deductions and records where deductions differ from applicable business rules.
5. **Market Trends:** Daily soybean modal prices and arrivals for Indore and Dewas, with Indore modal prices used as the main comparison reference.
6. **Payment Analysis:** Analysis of the number of days taken to pay farmers, where the required payment information is available.

**Reason:**

The proposed dashboard structure is intended to present the main procurement and market insights required by the project brief.

**Implementation:**

The dashboard will be designed for both desktop and mobile use.

The proposed layout may be adjusted following implementation findings and further client feedback.

---

## Decision 006: Testing and Reproducibility Approach

**Date:** 28 December 2026  
**Category:** Proposed team assumption  
**Status:** Pending implementation review

**Decision:**

The team proposes the following testing and reproducibility procedures:

1. **File and Structure Validation:** Confirm that all twelve monthly files can be loaded and contain the expected columns and data formats.
2. **Data Quality Checks:** Identify missing values, invalid records, duplicate records and inconsistent entries. Document corrections and exclusions with clear reasons.
3. **Unit Conversion Checks:** Verify that bag quantities are converted using 1 bag = 60 kg and purchase rates follow the working rate interpretation.
4. **Business Rule Checks:** Test quality deductions, mandi fees, transportation costs and agent commission against the documented business rules.
5. **Monthly Reconciliation:** Confirm that every source record is accounted for as loaded, corrected or set aside, with counts reconciling to the original files.
6. **Manual Calculation Checks:** Independently verify selected gate and mandi landed-cost calculations against the processing results.
7. **MSP Checks:** Verify that eligible yellow soybean purchases below MSP are correctly identified and reported.
8. **Privacy Checks:** Confirm that farmer names and phone numbers do not appear in dashboards, reports, logs, screenshots or public-facing project materials.
9. **Reproducibility Checks:** Run the processing pipeline at least twice from the supplied source files and confirm that it produces consistent results.

**Reason:**

These procedures are intended to establish the reliability, accuracy and repeatability of the analytical workflow.

**Implementation:**

Testing will be carried out during implementation. The testing approach will be documented alongside the results and any limitations identified.

---

## Decision 007: Standard Quality Basis and Soybean Classification

**Date:** 28 December 2026  
**Category:** Client-confirmed business rules  
**Status:** Confirmed

**Decision:**

The standard quality basis for soybean comparisons is:

- Moisture: 14%.
- Foreign matter (FM): 2%.

The 14% moisture benchmark is the applicable standard moisture basis for gate and mandi comparisons.

The 2% foreign matter benchmark applies separately to foreign-matter measurements. It does not replace, reduce, override or change the 14% moisture rule.

The moisture and foreign matter benchmarks are assessed independently. The 14% moisture rule remains unchanged regardless of the 2% foreign matter benchmark.

Additional quality and classification instructions:

1. Records showing moisture as "wet" will be interpreted as 14% moisture and flagged for review.
2. Dagi (stained beans) will be classified as Below FAQ.
3. Yellow and black soybean records will be analysed separately.
4. Black soybean purchases will not be compared against yellow soybean market prices or yellow soybean MSP.

**Reason:**

These instructions reflect the client's clarification of the required soybean quality basis and classification.

**Implementation:**

The corrected quality benchmarks and classifications will be applied consistently in the technical design, data processing, calculations, reports and dashboard. Moisture and foreign matter will be treated as separate quality measurements.

---

## Decision 008: Original Files, Working Copies, Corrections and Duplicate Records

**Date:** 28 December 2026  
**Category:** Client-confirmed data handling instruction  
**Status:** Confirmed

**Decision:**

The twelve original monthly purchase files must remain unchanged.

- All processing will be performed on working copies.
- Every correction made to a transaction must be documented with its reason.
- Valid records must be retained.
- Exact duplicate records will be handled by retaining one valid copy and setting aside the additional copies with documented reasons.
- Invalid or suspected test records will be set aside with clear explanations.
- All excluded records and their reasons for exclusion will be recorded.
- Original row counts will be reconciled against the final processing records.

**Reason:**

The client requires traceability and preservation of the supplied source data.

**Implementation:**

The original files will be kept separate from processed datasets. A data quality log will record corrections, duplicates, invalid records and unresolved issues.

---

## Decision 009: Primary Public Market Data Source

**Date:** 28 December 2026  
**Category:** Client-confirmed data source instruction  
**Status:** Confirmed

**Decision:**

Agmarknet is accepted as the primary source for public soybean market data for Indore and Dewas.

The required market information includes:

- Minimum price.
- Maximum price.
- Modal price.
- Market arrivals.
- Market and variety information where available.

**Reason:**

The client has confirmed that Agmarknet is acceptable as the primary public market data source.

**Implementation:**

- Agmarknet will be used as the primary source.
- Any alternative source used to fill a data gap must be documented.
- Source names, URLs, download dates and data coverage will be recorded.
- Missing observations will not be silently estimated or replaced.
- Any unresolved gaps will be documented in the data quality note.

---

## Decision 010: Missing Market Information and Market Mapping

**Date:** 28 December 2026  
**Category:** Project team decision based on client guidance  
**Status:** Documented

**Decision:**

Where a purchase record has a blank or unclear market field, the team will use the best available information in the supplied data to identify the market.

- Records with sufficient supporting information will be mapped to the appropriate market.
- Records that cannot be reliably placed will be flagged.
- Market mappings and the basis for each mapping will be documented.
- Missing public market observations will not be silently estimated or replaced.
- Any unresolved market mapping or data gap will be recorded for review.

**Reason:**

The client instructed the team to use the best available details when market information is blank and flag records that cannot be placed.

**Implementation:**

Market mapping will be handled through documented standardisation rules. Unresolved cases will remain identifiable in the processed data and data quality log.

---

## Decision 011: Naming Conventions and Data Standardisation

**Date:** 28 December 2026  
**Category:** Project team decision  
**Status:** Documented

**Decision:**

The team will establish consistent naming and standardisation conventions for the project.

These will cover:

- Column names.
- Date formats.
- Quantity units.
- Purchase rate units.
- Market names.
- Soybean variety descriptions.
- Quality classifications.
- Reference codes and identifiers.

**Reason:**

Consistent naming and standardisation are necessary for combining monthly files, validating records and producing reliable analysis.

**Implementation:**

The team will document the standardisation rules and apply them consistently during data processing.

Original source values will remain traceable so that standardised values can be related back to the supplied records.

---

## Decision 012: Mandi Landed Cost Components

**Date:** 28 December 2026  
**Category:** Client-confirmed business rule  
**Status:** Confirmed

**Decision:**

Mandi landed cost will include the applicable purchase value and additional charges.

The applicable charges are:

1. **Mandi Fee:** 1.5% of purchase value.
2. **Indore Transportation:** Rs 40 per quintal.
3. **Dewas Transportation:** Rs 60 per quintal.
4. **Agent Commission:** Rs 15 per quintal only where an agent is involved in the mandi transaction.

No agent commission will be applied to mandi purchases without an agent or to plant-gate purchases.

**Reason:**

The client requires gate and mandi comparisons to account for mandi fees, transportation and agent commission where applicable.

**Implementation:**

The processing calculations will include the applicable charges when determining total mandi landed cost. The resulting mandi landed cost will be used in the gate-versus-mandi comparison.

---

## Decision 013: Client Approval and Initial Data Slice

**Date:** 28 December 2026  
**Category:** Client instruction and project control  
**Status:** Design approved – first data slice pending client confirmation

**Decision:**

The client has approved the revised design based on the clarifications provided by the project team.

The team is authorised to proceed with the first data slice only.

**Reason:**

The client has confirmed that the main design requirements have been addressed and approved the design, while retaining the requirement to review and confirm the first data slice before wider implementation.

**Implementation:**

- Proceed with the first data slice using a working copy of the relevant source data.
- Apply the approved business rules and documented team assumptions.
- Record data-quality findings, corrections, exclusions and validation results.
- Submit the completed first data slice and supporting findings to the client.
- Await the client's confirmation of the first data slice before proceeding with the remaining data processing or wider implementation.

---

## Decision Log Maintenance

This decision log will be maintained throughout HarvestIQ Phase 1.

Any new client clarification, project team decision, proposed assumption or change to an existing decision will be recorded with:

- A unique decision number.
- The date of the decision.
- Its category and approval status.
- The decision or clarification.
- The reason for the decision.
- Its implementation implications.

The technical design document and the project decision log must remain consistent whenever a business rule, assumption or implementation decision changes.