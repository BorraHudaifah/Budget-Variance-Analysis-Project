# Variance Analysis Methodology

## Overview

This document outlines the analytical approach, formulas, and methodologies used in the Budget & Variance Analysis project.

## 1. Variance Calculation Framework

### 1.1 Absolute Variance
```
Absolute Variance = Actual - Budget
```

**Interpretation:**
- Positive variance: Actual exceeds budget
- Negative variance: Actual falls short of budget
- Zero variance: Perfect alignment with budget

**Application:**
- Used for all line items (revenue, costs, expenses)
- Provides absolute dollar impact of deviations

### 1.2 Percentage Variance
```
Percentage Variance = ((Actual - Budget) / Budget) × 100
```

**Interpretation:**
- Provides relative scale of variance
- Enables comparison across different sized categories
- Threshold: >±5% considered significant, >±10% requires immediate action

### 1.3 Favorable vs Unfavorable Classification

**Revenue & Income Items:**
- Favorable: Actual > Budget (positive variance)
- Unfavorable: Actual < Budget (negative variance)

**Cost & Expense Items:**
- Favorable: Actual < Budget (negative variance - under budget)
- Unfavorable: Actual > Budget (positive variance - over budget)

## 2. Financial Metrics Calculation

### 2.1 Revenue Metrics
```
Total Revenue = Sum of all product categories
  = Beverages + Snacks + Personal Care + Household + Fresh Foods
```

### 2.2 Profitability Metrics

**Gross Profit:**
```
Gross Profit = Total Revenue - COGS
```

**Gross Margin %:**
```
Gross Margin % = (Gross Profit / Total Revenue) × 100
```

**EBITDA:**
```
EBITDA = Gross Profit - Operating Expenses
Operating Expenses = Marketing + Staff Costs + Rent & Utilities + Logistics + IT & Admin
```

**EBITDA Margin %:**
```
EBITDA Margin % = (EBITDA / Total Revenue) × 100
```

### 2.3 Margin Analysis

**Margin Variance (in basis points):**
```
Margin Variance (bps) = (Actual Margin % - Budget Margin %) × 100
```

Example: If budget margin is 38.5% and actual is 36.2%:
```
Margin Variance = (36.2 - 38.5) × 100 = -230 bps
```

## 3. Variance Analysis Dimensions

### 3.1 Time-Series Analysis
- **Quarterly tracking**: Q1, Q2, Q3, Q4
- **Year-to-Date (YTD)**: Cumulative performance vs cumulative budget
- **Trend identification**: Sequential quarter comparison

### 3.2 Category Analysis

**Revenue Categories:**
1. Beverages
2. Snacks
3. Personal Care
4. Household Products
5. Fresh Foods

**Cost Categories:**
1. COGS (direct costs)
2. Operating Expenses:
   - Marketing
   - Staff Costs
   - Rent & Utilities
   - Logistics
   - IT & Administration

### 3.3 Materiality Thresholds

| Variance Level | Absolute ($) | Percentage (%) | Action Required |
|---------------|--------------|----------------|-----------------|
| Minor | <$50,000 | <5% | Monitor |
| Moderate | $50,000-$100,000 | 5%-10% | Review & Document |
| Significant | >$100,000 | >10% | Immediate Action |

## 4. Root Cause Analysis Framework

### 4.1 Volume vs Price Analysis
For revenue variances:
```
Total Revenue Variance = Volume Variance + Price Variance

Volume Variance = (Actual Volume - Budget Volume) × Budget Price
Price Variance = (Actual Price - Budget Price) × Actual Volume
```

### 4.2 Cost Variance Components
For COGS variances:
```
Total COGS Variance = Quantity Variance + Rate Variance + Mix Variance

Quantity Variance = (Actual Quantity - Budget Quantity) × Budget Rate
Rate Variance = (Actual Rate - Budget Rate) × Actual Quantity
Mix Variance = Impact of product mix changes
```

## 5. Decision Support Framework

### 5.1 Priority Matrix

| Impact (Variance) | Controllability | Priority |
|-------------------|-----------------|----------|
| High | High | P1 - Immediate Action |
| High | Low | P2 - Monitor & Escalate |
| Low | High | P3 - Optimize |
| Low | Low | P4 - Accept |

### 5.2 Action Item Generation Logic

**Criteria for Action Items:**
1. Variance >10% or >$100,000
2. Negative trend across multiple quarters
3. Impact on key metrics (EBITDA margin compression)
4. Controllable factors identified

**Action Item Components:**
- **Priority**: HIGH, MEDIUM, LOW
- **Category**: Specific line item
- **Issue Description**: Quantified variance
- **Root Cause Hypothesis**: Initial assessment
- **Recommended Action**: Specific, actionable steps
- **Owner**: Responsible function/department
- **Timeline**: Implementation deadline

## 6. Reporting Standards

### 6.1 Visual Standards
- **Green highlight**: Favorable variance
- **Red highlight**: Unfavorable variance
- **Yellow highlight**: Warning threshold exceeded
- **Bold text**: Key metrics and totals

### 6.2 Rounding Conventions
- **Revenue/Costs**: Round to nearest dollar ($1,234,567)
- **Percentages**: One decimal place (12.3%)
- **Basis points**: Whole numbers (230 bps)

### 6.3 Presentation Hierarchy
1. **Executive Summary**: High-level KPIs and critical variances
2. **Detailed Analysis**: Category-level deep dive
3. **Supporting Data**: Transaction-level detail (if available)
4. **Action Items**: Prioritized recommendations

## 7. Continuous Improvement

### 7.1 Budget Refinement
- Analyze variance patterns to improve future budgets
- Adjust assumptions based on actual performance
- Update seasonal factors and growth rates

### 7.2 Process Optimization
- Automate data collection and report generation
- Implement real-time tracking for high-priority items
- Develop predictive models for forecasting

### 7.3 KPI Evolution
- Review metric relevance quarterly
- Add new KPIs based on business priorities
- Retire outdated or non-actionable metrics

## 8. Assumptions & Limitations

### 8.1 Key Assumptions
- Budget represents best estimate at time of creation
- Actual data is accurate and complete
- External factors (market conditions) are normalized
- No major business model changes during period

### 8.2 Known Limitations
- Historical variances don't guarantee future patterns
- Some variances may be timing-related, not fundamental
- External shocks (pandemics, economic crises) may invalidate comparisons
- Budget may not reflect mid-year strategic pivots

## 9. References

### 9.1 Industry Standards
- Financial Accounting Standards Board (FASB) guidelines
- Management Accounting best practices (CIMA)
- Corporate FP&A standards

### 9.2 Related Frameworks
- Rolling forecasts
- Zero-based budgeting
- Activity-based costing
- Balanced scorecard

---

**Document Version:** 1.0  
**Last Updated:** January 2026  
**Owner:** Finance Analytics Team
