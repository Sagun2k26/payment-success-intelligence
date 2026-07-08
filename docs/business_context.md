# Business Context

## Internal Product Request

**To:** Product Analytics Team

**Date:** 15 June 2026

**Subject:** Investigation into Declining UPI Payment Success Rate

---


Over the past four weeks, we've observed a decline in our overall UPI payment success rate from **97.8% to 96.9%**.

Although the decrease appears small, our transaction volumes mean that even a fraction of a percent represents hundreds of thousands of additional failed payments every month.

We've also seen:

- Increased customer complaints regarding failed UPI transactions.
- Higher merchant support requests.
- Lower payment completion rates during peak hours.
- A noticeable increase in user drop-offs after failed payment attempts.

At this stage, we don't know whether the issue is related to:

- Specific partner banks
- Transaction amount
- Merchant category
- Network conditions
- User retry behaviour
- Time-of-day traffic
- Application version

Your task is to investigate the available transaction data and provide data-driven recommendations.

---

## Questions We'd Like Answered

### Overall Payment Health

- How has payment success changed over time?
- Which KPIs require immediate attention?

### Bank Performance

- Which banks contribute the most failures?
- Are failures concentrated among a few banks?

### Customer Behaviour

- Do customers retry after failures?
- How often do retries succeed?
- Which failure reasons cause customers to abandon payments?

### Merchant Analysis

- Which merchant categories experience the highest failure rates?
- Are high-value merchants affected differently?

### Operational Trends

- Do failures spike during specific hours?
- Are weekends different from weekdays?

### Product Improvements

Based on your findings, recommend the highest-impact product initiatives that could improve payment success while minimizing engineering effort.

---

## Success Criteria

The analysis should:

- Quantify the business impact of payment failures.
- Identify the largest drivers of unsuccessful payments.
- Prioritize opportunities using data.
- Recommend measurable product improvements.
- Provide an executive dashboard for ongoing monitoring.

---

## Expected Deliverables

- KPI report
- SQL analysis
- Product insights
- Executive dashboard
- Product recommendation document

Thanks,

**Priya Sharma**

Senior Product Manager – Payments