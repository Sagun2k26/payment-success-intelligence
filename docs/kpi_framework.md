# KPI Framework

## Objective

The primary objective of this project is to identify the factors contributing to the decline in UPI payment success and recommend product improvements that increase successful payment completion while maintaining a good user experience.

---

# North Star Metric

## Payment Success Rate

**Definition**

Percentage of payment attempts that complete successfully.

**Formula**

Payment Success Rate = Successful Payments / Total Payment Attempts × 100

**Why it matters**

This is the primary measure of payment reliability.

Increasing this metric directly improves:

- Customer trust
- Merchant conversion
- Revenue realization
- Overall product experience

---

# Primary KPIs

## 1. Payment Success Rate

Measures overall payment reliability.

Target

> Increase

---

## 2. Payment Failure Rate

Percentage of failed payment attempts.

Target

> Decrease

---

## 3. Retry Success Rate

Percentage of users who successfully complete payment after retrying.

Target

> Increase

---

## 4. Payment Completion Time

Average time from payment initiation to completion.

Target

> Decrease

---

## 5. User Drop-off Rate

Percentage of users who abandon payment after failure.

Target

> Decrease

---

# Input Metrics

These influence the North Star Metric.

## Bank Success Rate

Success rate grouped by issuing bank.

Questions answered:

- Which banks perform poorly?
- Are failures concentrated?

---

## Merchant Category Success Rate

Success rate across:

- Grocery
- Food Delivery
- Shopping
- Utilities
- Travel
- Entertainment

---

## Network Success Rate

Compare

- WiFi
- 4G
- 5G

---

## Device Success Rate

Compare

- Android
- iOS

---

## App Version Success Rate

Detect regressions introduced by new releases.

---

## Peak Hour Failure Rate

Measure failures during:

- Morning Peak
- Afternoon
- Evening Peak
- Night

---

# User Behaviour Metrics

## Retry Rate

Percentage of failed users who attempt another payment.

---

## Average Retry Count

Average retries before payment succeeds or user exits.

---

## Abandonment Rate

Users who never retry after failure.

---

## Time Between Retries

Average delay before attempting another payment.

---

# Operational Metrics

## Average Payment Duration

Time from payment initiation until completion.

---

## Timeout Rate

Percentage of failures due to timeout.

---

## Technical Failure Rate

Failures caused by technical issues.

---

## Bank Decline Rate

Failures caused by bank-side rejection.

---

# Business Metrics

## Merchant Conversion

Percentage of initiated payments that convert into successful purchases.

---

## Revenue at Risk

Estimated transaction value lost because of failed payments.

---

## High-Value Transaction Success Rate

Success rate for transactions greater than ₹5,000.

---

# Guardrail Metrics

These ensure improvements don't negatively impact the product.

## Duplicate Payment Rate

Should remain low.

---

## Average Retry Count

Should not increase excessively.

---

## Payment Processing Time

Should not increase because of retries.

---

## Customer Complaint Rate

Should not increase.

---

# Leading Indicators

These change before the North Star Metric changes.

- Bank timeout rate
- Retry rate
- Payment duration
- Peak-hour congestion
- Technical failure rate

---

# Lagging Indicators

These measure long-term business outcomes.

- Payment Success Rate
- Merchant Conversion
- Customer Satisfaction
- Revenue Loss

---

# KPI Prioritization

| Priority | KPI | Business Impact |
|----------|-----|-----------------|
| High | Payment Success Rate | Very High |
| High | Retry Success Rate | High |
| High | User Drop-off Rate | High |
| Medium | Payment Duration | Medium |
| Medium | Bank Success Rate | Medium |
| Medium | Merchant Success Rate | Medium |
| Low | Device Success Rate | Low |

---

# Metrics to be Calculated

The analysis will calculate:

- Overall Success Rate
- Success Rate by Bank
- Success Rate by Merchant Category
- Success Rate by Time of Day
- Success Rate by Network
- Success Rate by Device
- Retry Funnel
- Average Payment Duration
- User Abandonment
- Revenue Lost due to Failed Payments

---

# Success Criteria

The project will be considered successful if it can:

- Identify the major drivers of payment failures.
- Quantify the business impact of failures.
- Prioritize product improvements using data.
- Provide a reusable KPI framework for ongoing monitoring.