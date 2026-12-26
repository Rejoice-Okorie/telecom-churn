# Telecom customer churn: who is leaving and who should we keep?

**Business problem:** 26.5% of 7,043 customers have left, taking 30.5% of monthly revenue (139,131 of 456,117).

## 1. Data analytics (Python, SQL)
| Group | Churn rate |
|---|---|
| Month-to-month contract | 43% |
| Two-year contract | 3% |
| First 12 months | 47% |
| Fiber optic internet | 42% |
| Electronic check payment | 45% |

![Churn by contract](images/Contract.png)

## 2. Data science
Logistic regression, scored with 5-fold cross-validation: ROC AUC 0.85, precision 66%, recall 55%.
Contacting the riskiest 20% of customers reaches about half of all churners.

## 3. Business analytics
Offer to the riskiest 20% (1,408 customers). **Assumed:** offer costs 50 per customer, and a saved customer stays 12 more months.

| Churners saved | Revenue kept | Offer cost | Net |
|---|---|---|---|
| 10% | 92,511 | 70,400 | 22,111 |
| 20% | 185,022 | 70,400 | 114,622 |
| 30% | 277,533 | 70,400 | 207,133 |

**Recommendations**
1. Test the offer on part of the high-risk group and compare with a group that gets nothing.
2. Encourage month-to-month customers to move to longer contracts.
3. Improve support and onboarding in the first year.

See [RECOMMENDATION.md](RECOMMENDATION.md) for the advice and break-even analysis. The table above is revenue only; the break-even analysis also assumes a 60% margin.

## Limitations
- This is an IBM sample dataset, not records from a named company.
- Figures are revenue, not profit. The save rates are assumptions, not results.
- Patterns are associations, not proof of cause.

## Run it
    pip install pandas matplotlib scikit-learn
    python analysis.py
    python breakeven.py

Data: [IBM telco customer churn](https://github.com/IBM/telco-customer-churn-on-icp4d)
