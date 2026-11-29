# AI-Based Customer Churn Prediction and Retention Budget Optimization: A Business Decision Support Framework

**A Data Science and Business Analytics Project | Python | SQL | Machine Learning | PuLP | Streamlit**

## 1. Project Overview

This project develops a customer churn prediction and retention budget optimization framework using the IBM Telco Customer Churn dataset.

The main aim is to identify customers who are likely to leave a telecommunications company, estimate their value, and support better retention budget decisions.

The project combines machine learning, customer value analysis, and Linear Programming to support business decision-making.

## Project Links

**GitHub Repository:** https://github.com/emmatheo-creator/Customer-Churn-Prediction-Retention-System

**Live Streamlit Dashboard:** https://customer-churn-prediction-retention-system-jviuezbtrcnlywgmmwz.streamlit.app

## 2. Project Objectives

- Analyze customer data to identify churn patterns.
- Identify factors associated with customer churn.
- Develop and compare machine learning models.
- Estimate customer value and revenue at risk.
- Optimize customer selection under a limited retention budget.
- Develop an interactive Streamlit dashboard.

## 3. Dataset

The project uses the IBM Telco Customer Churn dataset, containing 7,043 customer records.

The dataset includes:
- Customer demographics.
- Contract information.
- Internet and phone services.
- Payment methods.
- Monthly and total charges.
- Customer churn status.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Jupyter Notebook | Data analysis |
| Pandas and NumPy | Data processing |
| Matplotlib and Seaborn | Data visualization |
| Scikit-learn | Machine learning |
| PuLP | Linear Programming optimization |
| Streamlit | Interactive dashboard |
| SQL | Database analysis |

## 5. Machine Learning Models

The following models were developed and compared:

- Logistic Regression
- Balanced Logistic Regression
- Random Forest

Balanced Logistic Regression achieved the highest recall of 78.6% and F1-score of 61.6% among the tested models.

## 6. Customer Value Analysis

Customer value was estimated using monthly charges multiplied by twelve.

**Estimated 12-Month Value = Monthly Charges × 12**

Revenue at risk was estimated using churn probability and customer value.

This measure is an estimated 12-month revenue proxy, not a complete Customer Lifetime Value calculation.

## 7. Retention Budget Optimization

PuLP was used to select priority customers under a limited budget.

The optimization assumptions were:

- Total budget: 10,000
- Cost per customer: 50
- Selected customers: 200
- Estimated revenue at risk: 182,321.30

Different retention effectiveness scenarios were also evaluated. These scenarios are assumptions and do not represent actual campaign results.

## 8. Streamlit Dashboard

The interactive dashboard contains:

1. Customer Churn Overview
2. Customer Value Analysis
3. Retention Budget Optimization
4. What-If Scenario Analysis
5. Decision Support and Recommendations
6. Research Findings and Conclusion

## 9. Project Structure

```text
Customer-Churn-Prediction-Retention-System/
│
├── data/
├── models/
├── notebooks/
├── powerbi/
├── reports/
├── screenshots/
├── SQL/
├── app.py
└── README.md
```

## 10. Key Findings

- Overall customer churn rate was 26.54%.
- Month-to-month contract customers had a higher churn rate.
- Balanced Logistic Regression achieved 78.6% recall.
- Customer value analysis helped identify high-value customer groups.
- Linear Programming supported customer selection under the available budget.

## 11. Project Limitations

- The dataset may not represent every telecommunications company.
- Customer value is estimated using 12-month charges.
- Actual retention campaign results are not available.
- Retention effectiveness and cost are based on assumptions.
- The system has not been tested as a live production system.

## 12. Author

**EMMANUEL THEODORY RUHUTA**

Bachelor of Computer Applications (BCA)  
Siksha 'O' Anusandhan University, India

GitHub: https://github.com/emmatheo-creator
