payment-success-intelligence/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── 01_generate_data.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_product_analysis.ipynb
│
├── sql/
│   ├── schema.sql
│   ├── insert.sql
│   ├── kpi_queries.sql
│   └── business_questions.sql
│
├── src/
│   ├── generator.py
│   ├── preprocess.py
│   ├── metrics.py
│   └── analysis.py
│
├── dashboard/
│   ├── app.py
│   └── components.py
│
├── docs/
│   ├── PRD.md
│   ├── assumptions.md
│   ├── recommendations.md
│   └── architecture.png
│
├── requirements.txt
└── images/