"""Customer churn: analysis, business case and prediction. Run: python analysis.py"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import roc_auc_score, precision_score, recall_score

# 1. DATA ANALYTICS: load, clean, explore
df = pd.read_csv("data/telco.csv")
# Blank TotalCharges belong to brand-new customers
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
df["churned"] = (df["Churn"] == "Yes").astype(int)
print(f"Customers: {len(df):,}  Churn rate: {df.churned.mean():.1%}")

df["tenure_group"] = pd.cut(df.tenure, [-1, 12, 24, 48, 72], labels=["0-12", "13-24", "25-48", "49-72"])
for col in ["Contract", "tenure_group", "InternetService", "PaymentMethod", "TechSupport"]:
    rate = df.groupby(col, observed=True).churned.mean() * 100
    print(f"\n{col}\n{rate.round(1)}")
    ax = rate.plot(kind="barh", figsize=(8, 3.5), color="#2f6690")
    ax.set(title=f"Churn rate by {col} (%)", ylabel="")
    ax.bar_label(ax.containers[0], fmt="%.0f%%")
    plt.tight_layout()
    plt.savefig(f"images/{col}.png", dpi=150)
    plt.close()

# 2. BUSINESS ANALYTICS: what does churn cost?
total = df.MonthlyCharges.sum()
lost = df.loc[df.churned == 1, "MonthlyCharges"].sum()
print(f"\nMonthly revenue: {total:,.0f}  Lost to churn: {lost:,.0f} ({lost/total:.1%})")

# 3. DATA SCIENCE: who is likely to leave?
num = ["tenure", "MonthlyCharges", "TotalCharges", "SeniorCitizen"]
cat = [c for c in df.select_dtypes(exclude="number").columns
       if c not in ["customerID", "Churn", "tenure_group"]]
model = make_pipeline(
    ColumnTransformer([("n", StandardScaler(), num), ("c", OneHotEncoder(), cat)]),
    LogisticRegression(max_iter=2000))
# Each customer is scored by a model that did not train on them
cv = StratifiedKFold(5, shuffle=True, random_state=42)
df["risk"] = cross_val_predict(model, df[num + cat], df.churned, cv=cv, method="predict_proba")[:, 1]
pred = df.risk >= 0.5
print(f"\nROC AUC: {roc_auc_score(df.churned, df.risk):.3f}  "
      f"Precision: {precision_score(df.churned, pred):.1%}  Recall: {recall_score(df.churned, pred):.1%}")

# 4. DECISION: test a retention offer on the riskiest 20%
target = df.nlargest(int(len(df) * 0.2), "risk")
print(f"\nTargeted: {len(target):,}  Actually churned: {target.churned.mean():.1%}  "
      f"Share of all churners: {target.churned.sum()/df.churned.sum():.1%}")
# ASSUMPTIONS (change these): one-off offer cost, share of churners saved, months kept
COST, MONTHS = 50, 12
for save in (0.10, 0.20, 0.30):
    gain = target.loc[target.churned == 1, "MonthlyCharges"].sum() * save * MONTHS
    net = gain - COST * len(target)
    print(f"Save {save:.0%}: revenue kept {gain:,.0f}, offer cost {COST*len(target):,.0f}, net {net:,.0f}")

df.drop(columns="tenure_group").to_csv("outputs/customers_scored.csv", index=False)
