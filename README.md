# Customer Churn Analysis

Which telecom customers leave, and who is at risk?

![Dashboard](dashboard.png)

## Tools
Python (pandas, scikit-learn), SQL (SQLite), Power BI (DAX)

## Data
[Telco Customer Churn on Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn),
7,043 customers

## Key findings
- Overall churn rate: 26.5%
- Month-to-month contracts: 42.7%, two-year: 2.8%
- Electronic check payers: 45.3%
- Without tech support: 41.6%, with it: 15.2%

## Model (logistic regression, 20% test data)
| Version | Accuracy | Precision | Recall |
|---|---|---|---|
| Default | 82% | 0.69 | 0.60 |
| Balanced | 75% | 0.52 | 0.83 |

## Suggested actions to test
- Offer incentives for longer contracts
- Encourage automatic payments
- Trial a tech support offer

## How to run
1. Save the CSV as `data/churn.csv`
2. `pip install pandas scikit-learn`
3. `python load_data.py`
4. `python analysis.py`
5. `python model.py`
6. Open `Customer-Churn.pbix` in Power BI Desktop
