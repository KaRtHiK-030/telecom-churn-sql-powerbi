# Telecom Customer Churn Analysis (Python + MySQL + Power BI)

## Project Overview
An end-to-end customer churn analysis for a telecom company covering **7,043 customers**. This project uses **Python** for data cleaning and feature engineering, **MySQL** for business-focused exploratory analysis, and **Power BI** for an interactive executive dashboard to identify key churn drivers and monthly revenue at risk.

## Dashboard Preview
![Telecom Customer Churn Dashboard](screenshots/churn_dashboard.png?v=2)

## Key Metrics
* **Total Customers:** 7,043
* **Churned Customers:** 1,869
* **Overall Churn Rate:** 26.5%
* **Monthly Revenue at Risk:** $139,131

## Key Business Insights
* **Contract Type is the #1 Churn Driver:** Month-to-month customers churn at **42.7%**, compared to just **11.3%** for one-year contracts and **2.8%** for two-year contracts.
* **First-Year Retention is Critical:** Customers in their first year (`0–1 Year` tenure) churn at **47.4%**, dropping steadily to **9.5%** among `4+ Year` customers.
* **Payment Method Friction:** Customers paying via **Electronic check** have a **45.3%** churn rate—more than double that of automatic bank transfers (**16.7%**) or automatic credit cards (**15.2%**).
* **Fiber Optic Risk:** **Fiber optic** internet users churn at **41.9%**, compared to **19.0%** for DSL users, pointing to potential pricing or service-quality issues.

## Recommendations
1. **Incentivize Annual Contracts:** Offer a 1-month discount or loyalty perk to migrate high-risk month-to-month subscribers to 1-year or 2-year plans.
2. **Strengthen 90-Day Onboarding:** Launch proactive check-ins and support outreach during the first 12 months, where nearly half of all churn occurs.
3. **Promote Auto-Pay:** Provide a small monthly billing credit to move Electronic check users onto automatic bank transfer or credit card payments.
4. **Audit Fiber Optic Experience:** Investigate pricing competitiveness and technical support tickets for Fiber optic plans.

## Tech Stack & Project Structure
* **Python (`python/clean_telco_data.py`):** Handled 11 blank `TotalCharges` records, deduplicated customer IDs, and engineered the `TenureGroup` segmentation column.
* **MySQL (`sql/churn_analysis.sql`):** Aggregated churn rates, revenue at risk, and customer segments across contract type, tenure, payment method, and internet service.
* **Power BI (`powerbi/telco_churn_dashboard.pbix`):** Built 4 DAX measures (`Total Customers`, `Churned Customers`, `Churn Rate %`, `Monthly Revenue at Risk`), an interactive `Contract` slicer, and 4 segmented churn visuals.

```text
telecom-churn-sql-powerbi/
├── data/
│   ├── telco_churn.csv
│   └── telco_churn_clean.csv
├── python/
│   └── clean_telco_data.py
├── sql/
│   └── churn_analysis.sql
├── powerbi/
│   └── telco_churn_dashboard.pbix
├── screenshots/
│   └── churn_dashboard.png
└── README.md
```

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
