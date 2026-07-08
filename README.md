# 💳 PaymentPulse – UPI Product Analytics Case Study

A Product Analytics project that analyzes synthetic UPI payment data to identify payment failure patterns and recommend product improvements.

The project simulates how Product Analysts at fintech companies use SQL, Python, dashboards, and business thinking to improve payment success rate.

---

# Business Problem

Millions of UPI payments are processed every day.

Even a small increase in payment failures can reduce:

- Customer Trust
- Merchant Conversion
- Payment Completion Rate

This project answers one business question:

> **Which product improvements can increase UPI payment success rate?**

---

# Dataset

Synthetic dataset containing **50,000 UPI transactions** generated using Python.

Each transaction contains:

- Transaction ID
- Timestamp
- Bank
- Merchant Category
- Amount
- Payment Status
- Failure Reason
- Retry Count
- Payment Duration
- Device Type
- Network Type
- City
- App Version

---

# Tech Stack

- Python
- PostgreSQL
- SQL
- Pandas
- Streamlit
- Plotly
- Faker
- SQLAlchemy

---

# Project Structure

payment-success-intelligence/

├── dashboard/

├── data/

├── docs/

├── notebooks/

├── case_study/

├── sql/

├── src/

└── README.md

---

# Product KPIs

The dashboard tracks

- Payment Success Rate
- Payment Failure Rate
- Retry Rate
- Average Payment Duration
- Payment Volume
- Failed Payment Value

---

# Dashboard

The dashboard includes

- KPI Cards
- Daily Success Trend
- Success Rate by Bank
- Merchant Category Performance
- Failure Reason Distribution
- Transactions by Hour
- Product Recommendations

---

# Key Insights

### Bank Performance

Some partner banks consistently underperform compared to others.

Recommendation:

- Bank Health Indicator
- Partner Bank Monitoring

---

### Timeout Failures

Bank Timeout is the leading failure reason.

Recommendation:

- Smart Retry
- Better Failure Messaging

---

### Peak Hour Traffic

Evening hours experience the highest payment volume.

Recommendation

- Scale monitoring
- Dynamic timeout tuning
- Infrastructure alerts

---

### Merchant Categories

Some merchant categories show lower success rates.

Recommendation

- Category-level monitoring
- Merchant integration audits

---

# Product Recommendations

## Smart Retry

Automatically retry timeout failures before displaying failure.

---

## Bank Health Indicator

Display partner bank availability in real time.

---

## Peak Hour Monitoring

Increase monitoring during high traffic windows.

---

## Merchant Health Dashboard

Track payment performance by merchant category.

---

## App Version Monitoring

Track payment success after every application release.

---

# Business Impact

If payment success improves by **0.5%**

Current Dataset

50,000 Transactions

↓

250 additional successful payments

Potential Benefits

- Better customer experience
- Higher merchant conversion
- Lower support tickets

---

# Running the Project

Create virtual environment

```bash
python3 -m venv .venv
```

Activate

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Generate dataset

```bash
python -m src.generator
```

Load into PostgreSQL

```bash
python -m src.load_data
```

Run dashboard

```bash
streamlit run dashboard/app.py
```

---

# Future Improvements

- Real NPCI-inspired data patterns
- A/B Testing simulation
- Smart Retry experiment analysis
- Cohort analysis
- Funnel analysis
- User retention
- Churn analysis

---

# Author

**Sagun Patwari**

Software Engineer | Product Analytics | Backend Engineering