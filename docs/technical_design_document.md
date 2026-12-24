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

- Analyse twelve months of soybean purchase records.
- Clean and validate the supplied data.
- Compare gate and mandi purchase costs.
- Compare eligible yellow soybean purchases against the official MSP.
- Analyse soybean quality and deductions.
- Develop an interactive management dashboard.
- Produce a findings report and data quality note.

## 3. Data Sources

The project will use:

1. Twelve monthly purchase files supplied by the client.
2. The client's Daily Purchase Register as a reference.
3. Public soybean market prices and arrivals from Agmarknet for Indore and Dewas.

The original client files will remain unchanged.

## 4. Technology and Tools

The proposed tools are:

- Python 3.11 or later – data processing.
- DuckDB – data querying and storage.
- Pandas – data manipulation.
- Pandera – data validation.
- Streamlit – dashboard development.
- GitHub – version control.
- Docker and GitHub Actions – reproducibility and automated testing.

## 5. Data Processing

The pipeline will:

- Load all twelve monthly files.
- Standardise dates, quantities, rates and market names.
- Convert quantities into quintals.
- Identify duplicates and test records.
- Validate missing and inconsistent values.
- Record corrections and excluded records.
- Ensure all original rows are accounted for.

## 6. Business Rules

The agreed rules include:

- One bag equals 60 kilograms.
- Rates below 100 are treated as rates per kilogram.
- Other rates are treated as rates per quintal.
- Standard quality is 10% moisture and 2% foreign matter.
- Each full percentage above either standard attracts a 1% weight deduction.
- Mandi fee is 1.5% of purchase value.
- Indore transport is ₹40 per quintal.
- Dewas transport is ₹60 per quintal.
- Agent commission is ₹15 per quintal, following the client's clarification.
- Records marked "wet" will be treated as 14% moisture and flagged.
- Black soybean will be analysed separately from yellow soybean.

Outstanding calculation decisions will be documented in the project decision log.

## 7. Market Data Integration

Agmarknet data will provide daily soybean minimum, maximum and modal prices, together with arrivals.

The team will record the source, download date, market mapping and missing trading days.

Missing data will not be silently replaced.

## 8. Proposed Data Model

The analytical database will contain:

- Purchases
- Farmers
- Agents
- Buy Points
- Calendar
- Daily Public Prices
- Data Quality Log

Farmer identities will be represented using codes in analytical outputs.

## 9. Dashboard Design

A Streamlit dashboard will be developed with the following sections:

- Procurement Overview
- Gate versus Mandi Cost Comparison
- MSP Analysis
- Quality and Deduction Analysis
- Indore and Dewas Market Trends

The dashboard will be designed to work on both desktop and mobile screens.

## 10. Privacy and Security

- Original client files will not be uploaded to the public repository.
- Farmer names and phone numbers will not appear in reports or dashboards.
- The repository will remain private.
- Code changes will be managed through GitHub.

## 11. Testing and Reproducibility

The team will test:

- Data formats and column requirements.
- Quantity and rate conversions.
- Duplicate detection.
- Quality deductions.
- Business calculations.
- Monthly row-count reconciliation.

The pipeline will be designed to run consistently from the original data files.

## 12. Project Deliverables

The expected deliverables are:

- Project source code.
- Clean analytical datasets.
- Data quality note.
- Interactive dashboard.
- Findings report.
- Run logs.
- Technical design document.
- Release note.
- Demonstration video.

## 13. Outstanding Decisions

The team will document decisions concerning:

- Missing moisture and foreign matter values.
- Combined quality deductions.
- Standard naming conventions.
- Records with unclear market information.
- Application of agent commission.

These decisions will be recorded before the relevant calculations are finalised.

## 14. Client Approval

This document is submitted for review and approval.

Implementation beyond the first data slice will proceed only after written client approval.

**Client Representative:** Ritika Jain  
**Designation:** Head of Procurement  
**Approval Status:** Pending