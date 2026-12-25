# HARVESTIQ – PROJECT DECISION LOG

**Client:** Malwa Soya Processors Pvt. Ltd.  
**Project:** Soybean Procurement Analytics  
**Prepared by:** LogicVeda Technologies

## Decision 001 – Agent Commission Applicability

**Date:** 25 December 2026  
**Decision source:** Client clarification from Ritika Jain, Head of Procurement.

**Question:** Should the ₹15 per quintal agent commission apply to every mandi purchase or only purchases involving an agent?

**Client's decision:**
- Apply ₹15 per quintal commission only to mandi purchases where an agent is involved.
- Apply no agent commission to mandi purchases without an agent.

**Implementation:**
- Mandi purchase with an agent: include ₹15 per quintal.
- Mandi purchase without an agent: include ₹0 commission.
- Plant-gate purchases: no mandi agent commission.

**Status:** Confirmed by client.

**Impact:** This rule will be applied when calculating mandi landed costs.

## Decision 002 – Handling Missing Moisture and Foreign Matter Values

**Date:** 25 December 2026  
**Decision source:** Project team decision, based on client instruction.

**Issue:** Some purchase records may have missing moisture or foreign matter (FM) measurements.

**Team decision:**
- Missing moisture or FM values will not be estimated or automatically replaced with standard values.
- Original purchase records will be retained.
- Missing measurements will remain blank and be flagged in the data quality log.
- Records missing either measurement will be excluded from calculations requiring complete quality adjustment or full deduction validation.
- Such records may still be included in other analyses where the missing measurement is not required, including purchase volume and purchase value.

**Reason:** This prevents unsupported assumptions from affecting quality-adjusted prices and deduction calculations while preserving valid purchase transactions.

**Status:** Project team decision – to be documented and applied consistently.

## Decision 003 – Combining Moisture and Foreign Matter Deductions

**Date:** 25 December 2026  
**Decision source:** Project team decision based on the client's quality deduction rule.

**Issue:** The client's rule specifies a 1% weight deduction for each full percentage point above the moisture and foreign matter standards but does not specify how to combine both deductions.

**Team decision:**
- Calculate the moisture deduction separately.
- Calculate the foreign matter deduction separately.
- Add both deduction percentages to obtain the total deduction percentage.
- Apply the combined percentage once to the recorded net weight.

**Example:**
- Moisture: 12% against a 10% standard = 2% deduction.
- FM: 4% against a 2% standard = 2% deduction.
- Combined deduction = 4%.
- For 1,000 kg recorded net weight, adjusted weight = 960 kg.

**Reason:** This applies the client's stated deduction rule transparently without applying a sequential deduction that would produce a different result.

**Status:** Project team decision – pending consistency review.

## Decision 004 – Proposed Analytical Data Model

**Date:** 25 December 2026  
**Decision source:** Project team assumption following client feedback.

**Issue:** The client has not confirmed the proposed analytical table structure.

**Team assumption:**
The project will use separate related tables for:
- Purchases
- Farmers
- Agents
- Buy Points
- Calendar
- Daily Public Prices
- Data Quality Log

These tables will be linked using appropriate reference keys and transaction dates.

**Reason:** This structure is proposed to organise procurement transactions, reference information and public market data for reporting and analysis.

**Status:** Proposed team assumption – subject to client review.

## Decision 005 – Proposed Dashboard Design

**Date:** 25 December 2026  
**Decision source:** Project team assumption following client feedback.

**Issue:** The client has not yet confirmed the proposed dashboard layout.

**Team assumption:**
The dashboard will contain:
- Procurement Overview
- Gate vs Mandi Cost Comparison
- MSP Analysis
- Quality and Deduction Analysis
- Market Trends
- Payment Analysis

The dashboard will be developed using Streamlit and designed for desktop and mobile viewing.

**Reason:** The proposed sections are intended to address the analytical and management reporting requirements stated in the BRD.

**Status:** Proposed team assumption – subject to client review.

## Decision 006 – Proposed Testing and Reproducibility Approach

**Date:** 25 December 2026  
**Decision source:** Project team assumption following client feedback.

**Issue:** The client has not yet confirmed the proposed testing and reproducibility approach.

**Team assumption:**
The project will use:
- Automated data validation checks.
- Business rule and calculation tests.
- Monthly row-count reconciliation.
- Manual verification of selected calculations.
- Documented execution instructions.
- Repeatable processing from original source files using working copies.

**Reason:** These checks are intended to ensure data accuracy, traceability and consistent project outputs.

**Status:** Proposed team assumption – subject to client review.