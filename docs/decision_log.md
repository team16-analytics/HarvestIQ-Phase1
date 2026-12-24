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