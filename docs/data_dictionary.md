# Data Dictionary

## Overview

This project uses a synthetically generated UPI transaction dataset to simulate payment behavior across users, merchants, banks, and devices.

Each row represents **one payment attempt**.

The dataset is designed specifically to answer the product questions defined in the PRD.

---

# Dataset Summary

| Attribute | Value |
|------------|-------|
| Dataset Type | Synthetic |
| Records | ~50,000 |
| Time Period | 30 Days |
| Granularity | One row = One payment attempt |

---

# Columns

| Column | Type | Description |
|----------|------|-------------|
| transaction_id | UUID | Unique payment transaction ID |
| timestamp | DATETIME | Time when payment was initiated |
| user_id | STRING | Unique user identifier |
| merchant_id | STRING | Merchant identifier |
| merchant_category | STRING | Merchant business category |
| bank | STRING | User's primary bank |
| amount | DECIMAL | Transaction amount (₹) |
| payment_status | STRING | Success / Failed |
| failure_reason | STRING | Reason for failure (NULL if successful) |
| retry_count | INTEGER | Number of retry attempts |
| payment_duration_sec | INTEGER | Time taken to complete payment |
| device_type | STRING | Android / iOS |
| network_type | STRING | WiFi / 4G / 5G |
| city | STRING | User's city |
| app_version | STRING | Mobile app version |

---

# Merchant Categories

The dataset contains transactions from the following merchant types:

- Grocery
- Food Delivery
- Shopping
- Fuel
- Utilities
- Travel
- Entertainment
- Pharmacy

---

# Banks

Sample issuing banks:

- SBI
- HDFC
- ICICI
- Axis
- Kotak
- PNB
- Bank of Baroda
- Canara Bank

---

# Failure Reasons

Only failed transactions contain a failure reason.

Possible values:

- Bank Timeout
- Technical Error
- User Cancelled
- Authentication Failed
- Insufficient Balance
- NPCI Timeout

---

# Device Types

- Android
- iOS

---

# Network Types

- WiFi
- 4G
- 5G

---

# Amount Distribution

| Bucket | Range |
|---------|-------|
| Small | ₹1 – ₹500 |
| Medium | ₹501 – ₹2,000 |
| Large | ₹2,001 – ₹10,000 |
| High Value | Above ₹10,000 |

---

# Business Rules

The synthetic dataset follows realistic business assumptions.

### Rule 1

Successful payments have no failure reason.

---

### Rule 2

Only failed payments may be retried.

---

### Rule 3

Retry count is zero for successful first-attempt payments.

---

### Rule 4

High-value transactions have a slightly higher probability of failure.

---

### Rule 5

Peak hours (9–11 AM and 7–10 PM) experience increased payment volume.

---

### Rule 6

Different banks have different baseline success rates.

---

### Rule 7

Payment duration is generally higher for failed transactions.

---

### Rule 8

Technical failures and timeout errors are more likely during peak hours.

---

# Intended Analysis

The dataset supports answering questions such as:

- Which banks have the lowest success rate?
- Which merchant categories experience the most failures?
- How effective are retries?
- Do failures increase during peak hours?
- Does transaction amount influence success?
- Which failure reasons cause the highest user abandonment?

---

# Notes

This dataset is entirely synthetic and generated for educational and portfolio purposes. It does not contain any confidential, proprietary, or real customer information.