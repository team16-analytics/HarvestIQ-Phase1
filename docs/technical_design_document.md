# HARVESTIQ – TECHNICAL DESIGN DOCUMENT

**Client:** Malwa Soya Processors Pvt. Ltd.  
**Project:** Soybean Procurement Analytics  
**Prepared by:** LogicVeda Technologies  
**Version:** 0.1 – Draft for Client Review  
**Status:** Pending Approval

## 1. Project Overview

HarvestIQ is a data analytics solution designed to help Malwa Soya Processors understand its soybean purchasing activities.

The system will compare plant-gate purchases with mandi purchases, taking product quality, transportation costs and other applicable charges into consideration.

## 2. Project Objectives

The project aims to:

- Load, clean and validate all twelve monthly soybean purchase files covering December 2025 to November 2026.
- Ensure every original transaction row is accounted for as loaded, corrected with a documented reason, or set aside with an explanation.
- Standardise transaction dates, quantities, rates, soybean varieties and market names.
- Convert all purchase quantities and relevant public market data into consistent units.
- Compare plant-gate and mandi purchase costs on a standard quality basis of 10% moisture and 2% foreign matter.
- Calculate mandi landed costs, including applicable mandi fees, transportation and agent commission.
- Compare eligible yellow soybean purchases against the official Minimum Support Price (MSP), including the weekly share of purchases below MSP.
- Analyse soybean quality, recorded deductions and differences between expected and recorded deductions.
- Compare gate and mandi purchase quality by week.
- Calculate the number of days taken to pay farmers where the required payment information is available.
- Develop a mobile-friendly interactive management dashboard.
- Produce a findings report and a data quality note documenting identified issues and their treatment.

## 3. Data Sources

The project will use the following data sources:

**3.1 Client Purchase Data**
- Twelve monthly soybean purchase files supplied by Malwa Soya Processors Pvt. Ltd., covering December 2025 to November 2026.
- These files will serve as the primary source for analysing procurement transactions.
- Original files will be preserved without manual modification.

**3.2 Daily Purchase Register**
- The client's Daily Purchase Register will be used as a reference for understanding transaction fields, purchase records and the structure of the supplied data.
- It will support data interpretation and validation but will not replace the original monthly purchase files.

**3.3 Public Market Data**
- Daily soybean wholesale market prices and arrivals will be obtained from Agmarknet for the Indore and Dewas markets.
- The required fields include minimum price, maximum price, modal price and arrivals.
- The target period is December 2025 to November 2026.

**3.4 Market Data Documentation and Validation**
For every downloaded public market dataset, the project will record:
- Source name and source URL.
- Download date and date range covered.
- Market and soybean variety information.
- Any market-name mapping applied.
- Missing trading days and any unresolved data gaps.

Public market data will be checked to ensure that prices are positive, minimum price does not exceed modal price, and modal price does not exceed maximum price. Prices will be standardised to rupees per quintal.

Missing market data will not be silently replaced or estimated. Any alternative source or treatment used to address a gap will be documented.

**3.5 Data Protection**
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

**5.1 Data Loading**
- Load all twelve monthly purchase files covering December 2025 to November 2026.
- Preserve the original files without manual editing.
- Record the number of rows loaded from each monthly file.

**5.2 Data Standardisation**
- Standardise column names, date formats, quantity units, purchase rates and market names.
- Convert purchase quantities into quintals, using the agreed conversion of 60 kg per bag.
- Apply the agreed rate interpretation: rates below ₹100 are treated as rupees per kilogram, while rates of ₹100 or more are treated as rupees per quintal.
- Keep yellow and black soybean records separate.

**5.3 Data Validation**
- Check that required columns are present and that values follow the expected formats.
- Validate dates, quantities, rates and other important transaction fields.
- Identify missing, invalid or inconsistent values.
- Stop the processing workflow with a clear error message if required structural checks fail.

**5.4 Duplicate and Test Record Handling**
- Identify exact duplicate records and suspected test records.
- Retain one copy of an exact duplicate and set aside the additional copies with documented reasons.
- Keep a record of all excluded records and the reasons for exclusion.

**5.5 Data Correction and Reconciliation**
- Document every correction made to a transaction.
- Account for every original transaction row as loaded, corrected with a documented reason, or set aside with an explanation.
- Reconcile the original row counts against the final processing records to ensure that no rows are silently lost.

**5.6 Data Quality Reporting**
- Maintain a data quality log showing identified problems, how each was handled and the number of affected records.
- Record unresolved issues for review rather than making undocumented assumptions.

## 6. Business Rules and Calculations

The system will apply the following business rules supplied or confirmed by the client:

**6.1 Quantity Conversion**
- One bag of soybean is equivalent to 60 kg.
- Purchase quantities will be converted into quintals, where 1 quintal = 100 kg.

**6.2 Purchase Rate Interpretation**
- Rates below ₹100 will be treated as rupees per kilogram.
- Rates of ₹100 or above will be treated as rupees per quintal.
- All purchase rates will be converted into rupees per quintal before comparison.

**6.3 Standard Soybean Quality**
- The standard quality benchmark is 10% moisture and 2% foreign matter (FM).
- Each full percentage point above either standard attracts a 1% weight deduction.
- Moisture and FM deductions will be calculated separately and added together before being applied once to the recorded net weight.
- For example, moisture of 12% and FM of 4% result in a combined 4% deduction.
- Only complete percentage points above each standard will count towards the deduction.
- Records showing moisture as "wet" will be interpreted as 14% moisture and flagged for review.
- Records missing moisture or FM measurements will follow the treatment documented in Decision 002 of the project decision log.
- The combined deduction method is a project team decision documented in Decision 003.

**6.4 Soybean Variety**
- Yellow and black soybean records will be analysed separately.
- Black soybean purchases will not be compared against yellow soybean market prices or MSP.

**6.5 Mandi Landed Cost**

For mandi purchases, landed cost will include:
- Purchase value.
- Mandi fee of 1.5% of purchase value.
- Transportation cost of ₹40 per quintal for Indore purchases or ₹60 per quintal for Dewas purchases.
- Agent commission of ₹15 per quintal only where an agent is involved in the transaction.
- No agent commission will be applied to mandi purchases without an agent.

The applicable charges will be included when calculating the total mandi landed cost.

**6.6 MSP Comparison**
- Eligible yellow soybean purchases will be compared against the officially published Minimum Support Price (MSP) for the relevant kharif season.
- The MSP value and its official source will be documented.
- Purchases below MSP will be identified, including their weekly share.

**6.7 Calculation Consistency**
- Quality-adjusted prices will be compared on the standard basis of 10% moisture and 2% FM.
- Calculation definitions will be maintained centrally so that the same business measure is not calculated differently across reports and dashboard pages.
- Any business rule requiring interpretation will be documented in the project decision log.

## 7. Market Data Integration

The project will integrate public soybean market data from Agmarknet for the Indore and Dewas Agricultural Produce Market Committee (APMC) markets.

**7.1 Data Collection**
- Collect daily soybean minimum, maximum and modal prices, together with market arrivals.
- Cover the period from December 2025 to November 2026.
- Retain downloaded source files in their original form.

**7.2 Data Preparation**
- Standardise market names, dates, soybean variety descriptions and price units.
- Convert public market prices into rupees per quintal where necessary.
- Keep yellow and black soybean market records separate where variety information is available.
- Record the source and download date for each dataset.

**7.3 Data Validation**
- Check that prices are positive.
- Confirm that minimum price does not exceed modal price and modal price does not exceed maximum price.
- Check for duplicate records for the same market, variety and date.
- Identify missing trading days and unresolved market or variety mappings.

**7.4 Missing Data Management**
- Missing market observations will be recorded and reported.
- No missing price or arrival value will be silently estimated or replaced.
- Where another source is used to check or address a gap, its source and treatment will be documented.
- Any unresolved gaps will be clearly identified in the data quality note.

**7.5 Integration with Purchase Data**
- Link public market data to the relevant purchase dates, markets and soybean varieties.
- Use the Indore modal price as the reference for the standard-quality price comparison required by the client.
- Keep the original public market observations available for traceability.

## 8. Proposed Data Model

The project will organise the processed data into related tables to support analysis, reporting and dashboard development.

**8.1 Purchases Table**
- Contains the cleaned purchase transaction records.
- Includes transaction date, purchase quantity, rate, purchase value, soybean variety, quality measurements, buy point and relevant reference codes.

**8.2 Farmers Table**
- Contains farmer reference codes required for analysis.
- Farmer names and phone numbers will remain restricted to the original client files and will not be exposed in analytical outputs.

**8.3 Agents Table**
- Contains agent reference codes and other necessary non-personal reference information.
- Agent identities will be represented using codes in reports and dashboard outputs.

**8.4 Buy Points Table**
- Contains the relevant purchase locations, including plant-gate and mandi locations such as Indore and Dewas.

**8.5 Calendar Table**
- Contains standardised calendar dates and date attributes to support daily, monthly and weekly analysis.

**8.6 Daily Public Prices Table**
- Contains daily public market prices and arrivals for the relevant markets and soybean varieties.
- Includes source and date information to support traceability.

**8.7 Data Quality Log**
- Records validation issues, corrections, duplicate or test records set aside, unresolved issues and the number of affected rows.

**8.8 Data Relationships and Measures**
- Tables will be linked using appropriate transaction dates, farmer codes, agent codes, buy-point codes and other reference keys.
- Business measures such as purchase quantity, quality-adjusted price, mandi landed cost and below-MSP purchase share will be defined centrally and reused across the dashboard and reports.

## 9. Dashboard Design

The project will deliver a mobile-friendly, interactive management dashboard using Streamlit.

The dashboard will present procurement performance, market comparisons and data quality insights through the following sections:

**9.1 Procurement Overview**
- Total soybean quantity purchased.
- Total purchase value.
- Purchase volume and value trends over time.
- Breakdown of purchases by buy point and soybean variety.

**9.2 Gate vs Mandi Cost Comparison**
- Compare plant-gate purchase costs with mandi landed costs.
- Include applicable mandi fees, transportation and agent commission.
- Compare prices on the standard quality basis of 10% moisture and 2% foreign matter.

**9.3 MSP Analysis**
- Compare eligible yellow soybean purchase prices against the official MSP.
- Show purchases below MSP.
- Present the weekly share of eligible purchases below MSP.

**9.4 Quality and Deduction Analysis**
- Analyse moisture and foreign matter levels.
- Compare recorded deductions with deductions expected under the agreed business rules.
- Identify transactions where recorded deductions differ from the expected deductions.
- Compare gate and mandi purchase quality by week.

**9.5 Market Trends**
- Show daily soybean modal prices and arrivals for Indore and Dewas.
- Compare relevant purchase prices with public market prices.
- Clearly identify missing market observations.

**9.6 Payment Analysis**
- Show the number of days taken to pay farmers where the required purchase and payment dates are available.

**9.7 Usability**
- Provide clear labels, filters and charts for management decision-making.
- Support desktop and mobile viewing.
- Exclude farmer names, phone numbers and other restricted personal information from dashboard displays.

## 10. Privacy and Security

The project will apply appropriate safeguards to protect client data and personal information throughout development.

**10.1 Protection of Client Files**
- Original client purchase files will be preserved without manual modification.
- Raw client files will be stored separately from the source-code repository.
- Raw files will not be uploaded to a public GitHub repository or shared without authorisation.

**10.2 Personal Information**
- Farmer names and phone numbers will remain restricted to the original client files.
- Analytical tables, dashboard displays, reports and exported datasets will use farmer reference codes instead of personal names.
- Agent identities will also be represented using reference codes where appropriate.
- Personal information will not appear in logs, screenshots, demonstration videos or other project deliverables.

**10.3 Repository Security**
- The project repository will remain private during development unless the client authorises a different arrangement.
- Credentials, passwords, access tokens and other secrets will not be committed to the repository.
- Only necessary project code and non-sensitive documentation will be version-controlled.

**10.4 Data Handling**
- Access to client data will be limited to authorised project members.
- Processed datasets will be checked to ensure that restricted personal information is not exposed before being used in reports or dashboard outputs.
- Any suspected data exposure will be reported and addressed promptly.

## 11. Testing and Reproducibility

The project will include automated checks and documented procedures to ensure that data processing and analytical calculations are accurate and repeatable.

**11.1 Data Validation Tests**
- Check that all required columns are present in the monthly purchase files.
- Validate date formats, quantities, purchase rates and other required fields.
- Check for missing, invalid and inconsistent values.
- Confirm that structural validation failures stop processing with a clear error message.

**11.2 Business Rule Tests**
- Test the conversion of bags and kilograms into quintals.
- Test the interpretation and conversion of purchase rates.
- Test quality adjustments using the agreed moisture and foreign matter rules.
- Verify mandi landed-cost calculations, including applicable fees, transportation and agent commission.
- Test MSP comparisons and the identification of purchases below MSP.
- Check that recorded deductions are compared against expected deductions correctly.

**11.3 Data Reconciliation**
- Compare the number of records loaded from each monthly file with the original row counts.
- Account for records loaded, corrected or set aside.
- Verify that duplicate and test records are documented.
- Investigate unexplained differences in record counts.

**11.4 Analytical Accuracy**
- Manually verify selected purchase transactions and calculations against the original records.
- Check selected weekly gate-versus-mandi comparisons.
- Confirm that dashboard figures agree with the underlying processed data.

**11.5 Reproducibility**
- Document the project setup and execution instructions.
- Design the processing workflow to run from the original source files without manual data editing.
- Aim to reproduce the same outputs when the workflow is executed again using the same input data and project configuration.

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

## 13. Outstanding Decisions and Clarifications

The following items require documented treatment or further clarification before the relevant calculations are finalised.

**13.1 Confirmed Client Clarifications**
- Records showing moisture as "wet" will be interpreted as 14% moisture and flagged.
- Black soybean purchases will be analysed separately from yellow soybean purchases.
- Exact duplicate records will be reduced to one retained record, with additional copies set aside and documented.
- Where market details are blank, the team will use available information to identify the market and flag records that remain unresolved.
- Missing moisture and foreign matter values will be handled using a documented team decision.
- The method for combining moisture and foreign matter deductions when both exceed their standards will be documented in the project decision log.
- Agent commission of ₹15 per quintal applies only to mandi purchases involving an agent. No commission will be applied to mandi purchases without an agent.

**13.2 Remaining Project Team Decisions**
- The treatment of missing moisture and foreign matter values is documented in Decision 002 of the project decision log.
- The method for combining moisture and foreign matter deductions is documented in Decision 003. Both deductions will be added together and applied once to the recorded net weight.
- Naming conventions and standardisation rules will be documented.
- Unresolved market mappings and missing public market observations will be documented and handled according to the project data quality procedures.

All project team decisions will be recorded in the decision log and applied consistently throughout the analysis.

## 14. Client Review and Approval

This technical design document is submitted to Malwa Soya Processors Pvt. Ltd. for review and approval.

The document describes the proposed data architecture, processing workflow, business rules, analytical approach, dashboard structure, testing procedures and project deliverables for HarvestIQ Phase 1.

Any outstanding clarification or implementation decision will be documented and addressed before the relevant functionality is finalised.

The project team will not proceed beyond the initial data slice until written client approval of the technical design has been received.

**Document Status:** Draft – Pending Client Review and Approval.

**Prepared by:** LogicVeda Technologies  
**Client Contact:** Ritika Jain, Head of Procurement  
**Project:** HarvestIQ – Soybean Procurement Analytics
