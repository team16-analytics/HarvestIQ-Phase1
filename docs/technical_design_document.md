# HARVESTIQ – TECHNICAL DESIGN DOCUMENT

**Client:** Malwa Soya Processors Pvt. Ltd.  
**Project:** Soybean Procurement Analytics  
**Prepared by:** LogicVeda Technologies  
**Version:** 0.2 – Revised Draft for Client Approval  
**Status:** Pending Client Approval  

## 1. Project Overview

HarvestIQ is a data analytics solution designed to help Malwa Soya Processors understand its soybean purchasing activities.

The system will compare plant-gate purchases with mandi purchases, taking product quality, transportation costs and other applicable charges into consideration.

## 2. Project Objectives

The project aims to:

- Load, clean and validate all twelve monthly soybean purchase files covering December 2025 to November 2026.
- Ensure every original transaction row is accounted for as loaded, corrected with a documented reason, or set aside with an explanation.
- Standardise transaction dates, quantities, rates, soybean varieties and market names.
- Convert all purchase quantities and relevant public market data into consistent units.
- Compare plant-gate and mandi purchase costs on a standard quality basis of 14% moisture and 2% foreign matter.
- Calculate mandi landed costs, including applicable mandi fees, transportation and agent commission.
- Compare eligible yellow soybean purchases against the official Minimum Support Price (MSP), including the weekly share of purchases below MSP.
- Analyse soybean quality, recorded deductions and differences between expected and recorded deductions.
- Compare gate and mandi purchase quality by week.
- Calculate the number of days taken to pay farmers where the required payment information is available.
- Develop a mobile-friendly interactive management dashboard.
- Produce a findings report and a data quality note documenting identified issues and their treatment.

## 3. Data Sources

The project will use the following data sources:

### 3.1 Client Purchase Data

- Twelve monthly soybean purchase files supplied by Malwa Soya Processors Pvt. Ltd., covering December 2025 to November 2026.
- These files will serve as the primary source for analysing procurement transactions.
- Original files will be preserved without manual modification.
- All data processing and corrections will be performed on working copies of the original files.

### 3.2 Daily Purchase Register

- The client's Daily Purchase Register will be used as a reference for understanding transaction fields, purchase records and the structure of the supplied data.
- It will support data interpretation and validation but will not replace the original monthly purchase files.

### 3.3 Public Market Data

- Daily soybean wholesale market prices and arrivals will be obtained primarily from Agmarknet for the Indore and Dewas markets.
- The required fields include minimum price, maximum price, modal price and arrivals.
- The target period is December 2025 to November 2026.
- Any alternative source used to fill gaps in the primary market data will be documented.

### 3.4 Market Data Documentation and Validation

For every downloaded public market dataset, the project will record:

- Source name and source URL.
- Download date and date range covered.
- Market and soybean variety information.
- Any market-name mapping applied.
- Missing trading days and any unresolved data gaps.

Public market data will be checked to ensure that prices are positive, minimum price does not exceed modal price, and modal price does not exceed maximum price. Prices will be standardised to rupees per quintal.

Missing market data will not be silently replaced or estimated. Any alternative source or treatment used to address a gap will be documented.

### 3.5 Data Protection

Client-supplied raw files will be kept separate from the public code repository and handled in a controlled environment. Personal information in the source files will not be exposed in analytical outputs.

The original client files will remain unchanged.

## 4. Technology and Tools

The project will use the following technologies:

- **Python 3.11 or later:** Main programming language for data processing, cleaning and automation.
- **Pandas:** Used for handling, transforming and analysing tabular data.
- **DuckDB:** Used for structured data storage and analytical queries.
- **Pandera:** Used to define and enforce data validation rules.
- **Streamlit:** Used to develop the interactive management dashboard.
- **Git and GitHub:** Used for version control, source-code management and collaboration.

**Supporting Tools**

- **Docker:** Proposed for creating a consistent project environment where required.
- **GitHub Actions:** Proposed for automating validation and testing workflows.

The project environment has been set up with Python and the core data-analysis dependencies. Supporting tools will be configured as needed during implementation.

## 5. Data Processing

The data processing workflow will follow these stages:

### 5.1 Data Loading

- Load all twelve monthly purchase files covering December 2025 to November 2026.
- Preserve the original files without manual editing and carry out all processing on working copies.
- Record the number of rows loaded from each monthly file.

### 5.2 Data Standardisation

- Standardise column names, date formats, quantity units, purchase rates and market names.
- Convert purchase quantities into quintals, using the agreed conversion of 60 kg per bag.
- Apply the agreed rate interpretation: rates below ₹100 are treated as rupees per kilogram, while rates of ₹100 or more are treated as rupees per quintal.
- Keep yellow and black soybean records separate.

### 5.3 Data Validation

- Check that required columns are present and that values follow the expected formats.
- Validate dates, quantities, rates and other important transaction fields.
- Identify missing, invalid or inconsistent values.
- Stop the processing workflow with a clear error message if required structural checks fail.

### 5.4 Duplicate and Test Record Handling

- Identify exact duplicate records and suspected test records.
- Retain one valid copy of an exact duplicate and set aside the additional copies with documented reasons.
- Keep a record of all excluded records and the reasons for exclusion.

### 5.5 Data Correction and Reconciliation

- Document every correction made to a transaction.
- Account for every original transaction row as loaded, corrected with a documented reason, or set aside with an explanation.
- Reconcile the original row counts against the final processing records to ensure that no rows are silently lost.

### 5.6 Data Quality Reporting

- Maintain a data quality log showing identified problems, how each was handled and the number of affected records.
- Record unresolved issues for review rather than making undocumented assumptions.

## 6. Business Rules and Calculations

The system will apply the following business rules supplied or confirmed by the client and documented project decisions:

### 6.1 Quantity Conversion

- One bag of soybean is equivalent to 60 kg.
- Purchase quantities will be converted into quintals, where 1 quintal = 100 kg.

### 6.2 Purchase Rate Interpretation

- Rates below ₹100 will be treated as rupees per kilogram.
- Rates of ₹100 or above will be treated as rupees per quintal.
- All purchase rates will be converted into rupees per quintal before comparison.

### 6.3 Standard Soybean Quality

- The standard quality benchmark is 14% moisture and 2% foreign matter (FM).
- Each full percentage point above either standard attracts a 1% weight deduction.
- Moisture and FM deductions will be calculated separately and added together before being applied once to the recorded net weight.
- For example, moisture of 16% and FM of 4% result in a combined 4% deduction: 2% for moisture and 2% for foreign matter.
- Only complete percentage points above each standard will count towards the deduction.
- Records showing moisture as "wet" will be interpreted as 14% moisture and flagged for review.
- Records missing moisture or FM measurements will follow the treatment documented in Decision 002 of the project decision log.
- The combined deduction method is a project team decision documented in Decision 003.

### 6.4 Soybean Variety and Quality Classification

- Yellow and black soybean records will be analysed separately.
- Black soybean purchases will not be compared against yellow soybean market prices or MSP.
- Dagi (stained beans) will be classified as Below FAQ.
- Soybean variety and quality classifications will be standardised and applied consistently during processing.

### 6.5 Mandi Landed Cost

For mandi purchases, landed cost will include:

- Purchase value.
- Mandi fee of 1.5% of purchase value.
- Transportation cost of ₹40 per quintal for Indore purchases or ₹60 per quintal for Dewas purchases.
- Agent commission of ₹15 per quintal only where an agent is involved in the transaction.
- No agent commission will be applied to mandi purchases without an agent.
- Agent commission will not be applied to plant-gate purchases.

The applicable charges will be included when calculating the total mandi landed cost.

### 6.6 MSP Comparison

- Eligible yellow soybean purchases will be compared against the officially published Minimum Support Price (MSP) for the relevant kharif season.
- The MSP value and its official source will be documented.
- Purchases below MSP will be identified, including their weekly share.
- Black soybean purchases will not be compared against yellow soybean MSP.

### 6.7 Calculation Consistency

- Quality-adjusted prices will be compared on the standard basis of 14% moisture and 2% FM.
- Calculation definitions will be maintained centrally so that the same business measure is not calculated differently across reports and dashboard pages.
- Any business rule requiring interpretation will be documented in the project decision log.

## 7. Market Data Integration

The project will integrate public soybean market data primarily from Agmarknet for the Indore and Dewas Agricultural Produce Market Committee (APMC) markets.

### 7.1 Data Collection

- Collect daily soybean minimum, maximum and modal prices, together with market arrivals.
- Cover the period from December 2025 to November 2026.
- Retain downloaded source files in their original form.
- Use Agmarknet as the primary source for Indore and Dewas market data.

### 7.2 Data Preparation

- Standardise market names, dates, soybean variety descriptions and price units.
- Convert public market prices into rupees per quintal where necessary.
- Keep yellow and black soybean market records separate where variety information is available.
- Record the source and download date for each dataset.
- Document any alternative source used to fill gaps in the primary data.

### 7.3 Data Validation

- Check that prices are positive.
- Confirm that minimum price does not exceed modal price and modal price does not exceed maximum price.
- Check for duplicate records for the same market, variety and date.
- Identify missing trading days and unresolved market or variety mappings.

### 7.4 Missing Data Management

- Missing market observations will be recorded and reported.
- No missing price or arrival value will be silently estimated or replaced.
- Where another source is used to check or address a gap, its source and treatment will be documented.
- Any unresolved gaps will be clearly identified in the data quality note.

### 7.5 Integration with Purchase Data

- Link public market data to the relevant purchase dates, markets and soybean varieties.
- Use the Indore modal price as the reference for the standard-quality price comparison required by the client.
- Keep the original public market observations available for traceability.

## 8. Proposed Data Model

The analytical data model below is a proposed team assumption. The client has asked the team to record its proposed table structure in the decision log and technical design document.

The proposed model will contain the following tables:

1. **Purchases:** Individual soybean purchase records, including purchase date, quantity, rate, quality measurements, buy point, market and agent codes where applicable.
2. **Farmers:** Farmer reference records using farmer codes only. Farmer names and phone numbers will not be included in analytical outputs.
3. **Agents:** Agent reference records using agent codes only.
4. **Buy Points:** Reference records identifying plant-gate and mandi purchase locations.
5. **Calendar:** Date reference table to support daily, weekly and monthly analysis.
6. **Daily Public Prices:** Daily soybean market prices and arrivals for Indore and Dewas, including minimum, maximum and modal prices.
7. **Data Quality Log:** Records of validation issues, corrections, excluded records and reasons for exclusion.

The tables will be connected using appropriate identifiers, such as purchase date, farmer code, agent code, buy-point code and market.

This structure is intended to support the reporting requirements in the BRD while maintaining data consistency and protecting farmer information.

**Status:** Proposed team assumption, documented for client review. The final structure may be adjusted if the client provides further direction.

## 9. Proposed Dashboard Design

The dashboard layout below is a proposed team assumption based on the reporting requirements in the BRD. The client has asked the team to document its proposed dashboard structure in the decision log and technical design document.

The proposed dashboard will contain the following sections:

1. **Procurement Overview:** Total purchase quantity, total purchase value, average purchase rate and purchase trends.
2. **Gate vs Mandi Cost Comparison:** Comparison of plant-gate purchase costs against mandi landed costs, including applicable mandi fees, transport and agent commission.
3. **MSP Analysis:** Comparison of eligible yellow soybean purchase prices against the official Minimum Support Price (MSP), including the weekly share of purchases below MSP.
4. **Quality and Deduction Analysis:** Analysis of moisture, foreign matter (FM), quality deductions and records where deductions differ from the applicable business rules.
5. **Market Trends:** Daily soybean modal prices and arrivals for Indore and Dewas, with Indore modal prices used as the main comparison reference.
6. **Payment Analysis:** Analysis of the number of days taken to pay farmers, where the required payment information is available.

The dashboard will be developed using Streamlit and designed to be usable on both desktop and mobile screens.

**Status:** Proposed team assumption, documented for client review. The final dashboard layout may be adjusted based on client feedback.

## 10. Privacy and Security

The project will apply appropriate safeguards to protect client data and personal information throughout development.

### 10.1 Protection of Client Files

- Original client purchase files will be preserved without manual modification.
- Raw client files will be stored separately from the source-code repository.
- Raw files will not be uploaded to a public GitHub repository or shared without authorisation.

### 10.2 Personal Information

- Farmer names and phone numbers will remain restricted to the original client files.
- Analytical tables, dashboard displays, reports and exported datasets will use farmer reference codes instead of personal names.
- Agent identities will also be represented using reference codes where appropriate.
- Personal information will not appear in logs, screenshots, demonstration videos or other project deliverables.

### 10.3 Repository Security

- The project repository will remain private during development unless the client authorises a different arrangement.
- Credentials, passwords, access tokens and other secrets will not be committed to the repository.
- Only necessary project code and non-sensitive documentation will be version-controlled.

### 10.4 Data Handling

- Access to client data will be limited to authorised project members.
- Processed datasets will be checked to ensure that restricted personal information is not exposed before being used in reports or dashboard outputs.
- Any suspected data exposure will be reported and addressed promptly.

## 11. Testing and Reproducibility

The testing and reproducibility approach below is a proposed team assumption, based on the BRD acceptance criteria and the technology requirements. The client has asked the team to document its proposed approach in the decision log and technical design document.

The project will use the following checks:

1. **File and Structure Validation:** Confirm that all twelve monthly files can be loaded and contain the expected columns and data formats.
2. **Data Quality Checks:** Identify missing values, invalid records, duplicate records and inconsistent entries. Record corrections and exclusions with clear reasons.
3. **Unit Conversion Checks:** Verify that bag quantities are converted using 1 bag = 60 kg and that purchase rates are converted according to the agreed rate rules.
4. **Business Rule Checks:** Test quality deductions, mandi fees, transport costs and agent commission against the documented business rules.
5. **Monthly Reconciliation:** Confirm that every source record is accounted for as loaded, corrected or set aside, with counts reconciling to the original files.
6. **Manual Calculation Checks:** Independently verify a selected week's gate and mandi landed-cost calculations against the pipeline results.
7. **MSP Checks:** Verify that eligible yellow soybean purchases below MSP are correctly identified and reported.
8. **Privacy Checks:** Confirm that farmer names and phone numbers do not appear in dashboards, reports, logs, screenshots or the public-facing project materials.
9. **Reproducibility Checks:** Run the pipeline at least twice from the supplied source files and confirm that it produces consistent results.

The pipeline will be organised so that the processing steps can be repeated without manually editing the original client files.

**Status:** Proposed team assumption, documented for client review. The final testing approach may be adjusted following client feedback.

## 12. Project Deliverables

The project will produce the following deliverables:

1. **Source Code:** Project source code, processing scripts, validation rules and supporting configuration files.
2. **Processed Datasets:** Cleaned and standardised analytical datasets, excluding restricted personal information.
3. **Data Quality Note:** A record of identified data issues, corrections, exclusions, unresolved problems and affected row counts.
4. **Interactive Dashboard:** A Streamlit management dashboard presenting procurement performance, cost comparisons, MSP analysis, quality insights and market trends.
5. **Findings Report:** A report of key procurement and market insights, with each finding traceable to its supporting data or analytical table.
6. **Run Logs:** Records of processing executions, validation results and relevant errors without exposing personal information.
7. **Technical Design Document:** The approved description of the proposed system design and implementation approach.
8. **Release Note:** A summary of the completed release, its features and any known limitations.
9. **Demo Video:** A screen-recorded demonstration of the completed solution and its key features.

## 13. Decisions, Assumptions and Outstanding Items

This section separates confirmed client instructions from decisions and assumptions made by the project team.

### 13.1 Confirmed Client Clarifications

The following points have been confirmed by the client:

1. The standard moisture benchmark for the quality comparison is 14%, not 10%.
2. Records marked "wet" should use 14% moisture and be flagged.
3. Foreign matter (FM) remains on a standard benchmark of 2%.
4. Black soybean should be analysed separately and not compared against yellow soybean prices or MSP.
5. Dagi (stained beans) should be classified as Below FAQ.
6. For duplicate records, retain one valid record and set aside the others with reasons.
7. Where the market is blank, use the best available details to identify it and flag records that cannot be placed.
8. The original twelve monthly files must remain unchanged. Processing must be carried out on working copies.
9. Corrections, duplicates and invalid records must be documented, with valid records retained.
10. Agmarknet is an acceptable primary source for Indore and Dewas market data. Any alternative source used to fill gaps must be documented.
11. Agent commission of ₹15 per quintal applies only to mandi purchases where an agent is involved. No commission applies where there is no agent or for plant-gate purchases.
12. The proposed data model, dashboard layout and testing and reproducibility approach must be documented as team assumptions in the decision log and technical design document.

### 13.2 Project Team Decisions

The following decisions have been documented in the project decision log based on client guidance:

1. Records with missing moisture or foreign matter values will be retained and flagged rather than assigned estimated values. They will be excluded only from calculations that require the missing quality measurement.
2. The combined moisture and foreign matter deduction will follow the additive method documented in Decision 003 of the decision log.
3. Naming conventions and standardisation rules will be documented and applied consistently.
4. Unclear market mappings and missing market observations will be flagged and documented rather than silently assumed or replaced.
5. Corrections will be documented, valid records retained, and duplicate or invalid records set aside with clear reasons.
6. The original monthly purchase files will remain unchanged, and all processing will be performed using working copies.

### 13.3 Proposed Team Assumptions for Client Review

The client asked the team to propose and document the following items:

1. **Data Model:** The proposed analytical table structure described in Section 8.
2. **Dashboard Layout:** The proposed dashboard sections described in Section 9.
3. **Testing and Reproducibility:** The proposed validation and testing approach described in Section 11.

These are team proposals, not confirmed client approvals. They remain open for client review.

### 13.4 Outstanding Items

Any unresolved data issues, market mappings, missing observations or changes to the proposed design will be recorded in the project decision log and communicated to the client where necessary.

## 14. Client Review and Approval

This technical design document is submitted to Malwa Soya Processors Pvt. Ltd. for review and approval.

The document describes the proposed data architecture, processing workflow, business rules, analytical approach, dashboard structure, testing procedures and project deliverables for HarvestIQ Phase 1.

Any outstanding clarification or implementation decision will be documented and addressed before the relevant functionality is finalised.

The project team will not proceed beyond the initial data slice until written client approval of the technical design has been received.

**Document Status:** Draft – Pending Client Review and Approval.

**Prepared by:** Team 16, LogicVeda Technologies  
**Client Contact:** Ritika Jain, Head of Procurement  
**Project:** HarvestIQ – Soybean Procurement Analytics